/**
 * 确定性伪随机数生成器（mulberry32）。
 *
 * 作用等价于 PyTorch 的固定随机种子：
 *   const rng = makeRng(42);
 *   rng(); // 第一次调用
 *   rng(); // 第二次调用
 * 只要 seed 相同，任何机器、任何浏览器上产生的序列都完全一致，
 * 因此「初始权重 + 训练数据 + 每轮打乱顺序」都可以被复现。
 */
export function makeRng(seed: number): () => number {
    let a = seed >>> 0;
    return () => {
        a = (a + 0x6d2b79f5) >>> 0;
        let t = Math.imul(a ^ (a >>> 15), 1 | a);
        t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
        return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
}

/** 随机取一个种子，供「🎲 换种子」按钮使用 */
export function randomSeed(): number {
    return (Math.random() * 0xffffffff) >>> 0;
}
