<script setup lang="ts">
defineProps<{
    title?: string;
    compact?: boolean;
}>();
</script>

<template>
    <div class="demo-tip" :class="{ compact }">
        <div class="tip-title">💡 {{ title ?? '运行提示' }}</div>
        <div class="tip-body">
            <slot>
                WebGL 演示依赖本机显卡与浏览器配置，不同机器上的速度可能有差别。演示已经固定了随机种子（默认 42，等价于 PyTorch 的 torch.manual_seed(42)），同一份配置在任何电脑上都会得到一致的结果；想换一组初始权重和训练数据，点「🎲」换个种子再训练。如果明显比文中慢很多，多半是浏览器没开硬件加速，或正在用节能模式下的核显。
            </slot>
        </div>
    </div>
</template>

<style scoped>
.demo-tip {
    margin: 16px 0;
    padding: 12px 16px;
    border: 1px solid var(--vp-c-divider);
    border-left: 3px solid var(--vp-c-brand-1);
    border-radius: 6px;
    background: var(--vp-c-bg-soft);
    font-size: 14px;
    line-height: 1.7;
}

.demo-tip.compact {
    padding: 8px 14px;
    font-size: 13px;
}

.tip-title {
    margin-bottom: 4px;
    font-weight: 600;
    color: var(--vp-c-text-1);
}

.tip-body {
    color: var(--vp-c-text-2);
}
</style>
