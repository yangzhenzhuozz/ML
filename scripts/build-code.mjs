// 构建前把 examples/ 整棵目录打包成一个 zip：docs/public/code.zip。
// 压缩包内根目录为 code/，因此读者解压后可按 code/08-Torch/torch.ts 这种路径引用。
// 关键设计：zip 是【构建产物】，只出现在构建输出/发布分支里，不进 git 源码树（已被 .gitignore 排除），
// 因此 git 中对源码的 diff、history 完全不受影响，且每次构建都从源码重新生成，天然与源码同步。
import { execFileSync } from 'node:child_process';
import { mkdirSync, readdirSync, rmSync } from 'node:fs';
import { dirname, join, relative } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..'); // 仓库根
const srcDir = join(root, 'examples');
const publicDir = join(root, 'docs', 'public');
const zipPath = join(publicDir, 'code.zip');
const legacyOutDir = join(publicDir, 'code'); // 旧的“每个目录一个 zip”产物，构建时清理
const ARC_PREFIX = 'code'; // 压缩包内的顶层目录名

// 递归收集目录内所有普通文件（返回相对 base 的路径，保留子目录结构）
function collectFiles(dir, base = dir) {
    const files = [];
    for (const entry of readdirSync(dir, { withFileTypes: true })) {
        if (entry.name === 'node_modules' || entry.name === '.git' || entry.name === '__pycache__') continue;
        if (entry.name.startsWith('.')) continue; // 跳过隐藏文件/目录
        const full = join(dir, entry.name);
        if (entry.isDirectory()) {
            files.push(...collectFiles(full, base));
        } else if (entry.isFile() && !entry.name.endsWith('.zip') && !entry.name.endsWith('.pyc')) {
            files.push(relative(base, full).split('\\').join('/'));
        }
    }
    return files;
}

mkdirSync(publicDir, { recursive: true });

// 清理上一次构建的产物，避免已删除目录残留旧包
rmSync(zipPath, { force: true });
rmSync(legacyOutDir, { recursive: true, force: true });

const files = collectFiles(srcDir);
if (files.length === 0) {
    console.warn('[generate:code] examples/ 下没有可打包的文件，跳过');
    process.exit(0);
}

// 用 python3 生成 zip（本地与 GitHub Actions ubuntu runner 都自带），避免引入额外 npm 依赖
const py = [
    'import os, sys, json, zipfile',
    'os.chdir(sys.argv[1])',
    'prefix = sys.argv[4]',
    'with zipfile.ZipFile(sys.argv[2], "w", zipfile.ZIP_DEFLATED) as z:',
    '    for f in json.loads(sys.argv[3]):',
    '        z.write(f, os.path.join(prefix, f))',
].join('\n');

try {
    execFileSync('python3', ['-c', py, srcDir, zipPath, JSON.stringify(files), ARC_PREFIX], { stdio: 'pipe' });
    console.log(`[generate:code] 已生成 ${join('public', 'code.zip')}（${files.length} 个文件，解压后根目录为 ${ARC_PREFIX}/）`);
} catch {
    console.warn('[generate:code] python3 不可用，跳过 zip 生成（页面下载链接将暂不可用）');
}