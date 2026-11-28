<template>
    <div class="echarts-wrapper">
        <div ref="chartRef" class="chart-container"></div>
    </div>
</template>

<script setup lang="ts">
import { EChartsType } from 'echarts';
import { ECBasicOption } from 'echarts/types/dist/shared';
import {
    onMounted,
    onUnmounted,
    useTemplateRef,
    watch,
    type PropType,
} from 'vue';

const props = defineProps({
    exprs: {
        type: Array as PropType<
            {
                u: { min: number; max: number; step: number };
                v: { min: number; max: number; step: number };
                x: string;
                y: string;
                z: string;
            }[]
        >,
        required: true,
    },
    title: { type: String, default: '' },
    range: { type: Number, default: 2 }, // 立方体视野范围 [-range, range]
});

const chartRef = useTemplateRef('chartRef');
let myChart: EChartsType | null = null;

const desmosColors = ['#c74440', '#2d70b3', '#388c46', '#6042a6', '#fa7e19'];

const renderChart = async () => {
    if (!chartRef.value) return;
    const echarts = await import('echarts');
    //@ts-ignore
    await import('echarts-gl');
    const { compile } = await import('mathjs');

    const bound = props.range;

    // 预计算每个曲面的 CVV 精确裁剪网格
    const surfacesData = props.exprs.map((item) => {
        const ex = compile(item.x);
        const ey = compile(item.y);
        const ez = compile(item.z);

        const uMin = Math.min(item?.u?.min ?? -bound, -bound);
        const uMax = Math.max(item?.u?.max ?? bound, bound);
        const vMin = Math.min(item?.v?.min ?? -bound, -bound);
        const vMax = Math.max(item?.v?.max ?? bound, bound);

        // 采样分辨率（100x100 网格兼顾极致平滑与流畅帧率）
        const steps = 100;
        const du = (uMax - uMin) / steps;
        const dv = (vMax - vMin) / steps;

        const evalPoint = (u: number, v: number): [number, number, number] => [
            Number(ex.evaluate({ u, v })),
            Number(ey.evaluate({ u, v })),
            Number(ez.evaluate({ u, v })),
        ];

        const isInsideCVV = (p: [number, number, number]) =>
            Number.isFinite(p[0]) &&
            Number.isFinite(p[1]) &&
            Number.isFinite(p[2]) &&
            Math.abs(p[0]) <= bound &&
            Math.abs(p[1]) <= bound &&
            Math.abs(p[2]) <= bound;

        // 1. 采样原始网格
        const rawPoints: [number, number, number][][] = [];
        const insideMask: boolean[][] = [];

        for (let i = 0; i <= steps; i++) {
            const u = uMin + i * du;
            const rowPts: [number, number, number][] = [];
            const rowMask: boolean[] = [];
            for (let j = 0; j <= steps; j++) {
                const v = vMin + j * dv;
                const pt = evalPoint(u, v);
                rowPts.push(pt);
                rowMask.push(isInsideCVV(pt));
            }
            rawPoints.push(rowPts);
            insideMask.push(rowMask);
        }

        // 2. 模拟 CVV 裁剪：将跨边界的外部顶点二分收缩到与立方体的精确交线上
        const clippedGrid: [number, number, number][][] = [];
        const neighbors = [
            [-1, 0], [1, 0], [0, -1], [0, 1],
            [-1, -1], [-1, 1], [1, -1], [1, 1],
        ];

        for (let i = 0; i <= steps; i++) {
            const row: [number, number, number][] = [];
            for (let j = 0; j <= steps; j++) {
                if (insideMask[i][j]) {
                    row.push(rawPoints[i][j]);
                    continue;
                }

                // 查找相邻的内部点
                let inNeighbor: [number, number] | null = null;
                for (const [di, dj] of neighbors) {
                    const ni = i + di;
                    const nj = j + dj;
                    if (
                        ni >= 0 &&
                        ni <= steps &&
                        nj >= 0 &&
                        nj <= steps &&
                        insideMask[ni][nj]
                    ) {
                        inNeighbor = [ni, nj];
                        break;
                    }
                }

                if (!inNeighbor) {
                    // 完全远离边界的外部点直接丢弃
                    row.push([NaN, NaN, NaN]);
                } else {
                    // 二分法求曲面与 [-bound, bound]^3 边界的精确交点
                    let uIn = uMin + inNeighbor[0] * du;
                    let vIn = vMin + inNeighbor[1] * dv;
                    let uOut = uMin + i * du;
                    let vOut = vMin + j * dv;
                    let bestPt = rawPoints[inNeighbor[0]][inNeighbor[1]];

                    for (let k = 0; k < 12; k++) {
                        const uMid = (uIn + uOut) * 0.5;
                        const vMid = (vIn + vOut) * 0.5;
                        const midPt = evalPoint(uMid, vMid);
                        if (isInsideCVV(midPt)) {
                            uIn = uMid;
                            vIn = vMid;
                            bestPt = midPt;
                        } else {
                            uOut = uMid;
                            vOut = vMid;
                        }
                    }
                    row.push(bestPt);
                }
            }
            clippedGrid.push(row);
        }

        return { steps, clippedGrid };
    });

    if (!myChart) {
        myChart = echarts.init(chartRef.value);
    }

    const commonAxisStyle = {
        type: 'value' as const,
        min: -bound,
        max: bound,
        interval: bound / 2,
        axisLine: { lineStyle: { color: '#aaa', width: 1 } },
        axisTick: { lineStyle: { color: '#aaa', width: 1 } },
        axisLabel: {
            color: '#666',
            fontSize: 11,
            margin: 8,
            formatter: (v: number) => {
                if (Math.abs(v) < 1e-6 || Math.abs(Math.abs(v) - bound) < 1e-6) {
                    return '';
                }
                return Number(v.toFixed(2));
            },
        },
        splitLine: { show: false },
    };

    const option: ECBasicOption = {
        backgroundColor: '#ffffff',
        title: {
            text: props.title,
            left: 'center',
            top: 8,
            textStyle: { fontSize: 16, color: '#333' },
        },
        tooltip: {},
        xAxis3D: { ...commonAxisStyle, name: 'X' },
        yAxis3D: { ...commonAxisStyle, name: 'Y' },
        zAxis3D: { ...commonAxisStyle, name: 'Z' },
        grid3D: {
            boxWidth: 100,
            boxDepth: 100,
            boxHeight: 100,
            light: {
                main: {
                    intensity: 1.15,
                    shadow: false,
                    alpha: 45,
                    beta: 45,
                },
                ambient: { intensity: 0.45 },
            },
            viewControl: {
                projection: 'perspective',
                distance: 215,
                alpha: 22,
                beta: 34,
                autoRotate: false,
            },
        },
        series: [
            // z = 0 半透明参考网格平面
            {
                type: 'surface',
                silent: true,
                parametric: true,
                shading: 'color',
                itemStyle: { color: 'rgba(220, 225, 230, 0.35)' },
                wireframe: {
                    show: true,
                    lineStyle: { color: 'rgba(130, 130, 130, 0.35)', width: 0.8 },
                },
                parametricEquation: {
                    u: { min: -bound, max: bound, step: bound / 4 },
                    v: { min: -bound, max: bound, step: bound / 4 },
                    x: (u: number) => u,
                    y: (_u: number, v: number) => v,
                    z: () => 0,
                },
            },
            // CVV 精确裁剪后的函数曲面
            ...surfacesData.map((surface, index) => ({
                type: 'surface',
                shading: 'lambert',
                itemStyle: {
                    color: desmosColors[index % desmosColors.length],
                },
                wireframe: { show: false },
                parametric: true,
                parametricEquation: {
                    u: { min: 0, max: surface.steps, step: 1 },
                    v: { min: 0, max: surface.steps, step: 1 },
                    x: (i: number, j: number) => surface.clippedGrid[i][j][0],
                    y: (i: number, j: number) => surface.clippedGrid[i][j][1],
                    z: (i: number, j: number) => surface.clippedGrid[i][j][2],
                },
            })),
        ],
    };

    myChart.setOption(option, true);
};

const handleResize = () => myChart?.resize();

onMounted(() => {
    renderChart();
    window.addEventListener('resize', handleResize);
});

onUnmounted(() => {
    window.removeEventListener('resize', handleResize);
    myChart?.dispose();
});

watch(
    () => [props.exprs, props.range],
    () => renderChart(),
    { deep: true },
);
</script>




<style scoped>
.echarts-wrapper {
    margin: 2rem 0;
    border: 1px solid var(--vp-c-divider);
    border-radius: 8px;
    background-color: var(--vp-c-bg-soft);
    padding: 15px;
}
.chart-container {
    width: 100%;
    aspect-ratio: 16 / 10;
}
</style>
