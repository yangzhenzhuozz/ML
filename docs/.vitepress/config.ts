import { defineConfig } from 'vitepress';
import { withSidebar } from 'vitepress-sidebar';
import katexPlugin from '@vscode/markdown-it-katex';
import { withMermaid } from 'vitepress-mermaid-viewer';

export default withMermaid({
    ...defineConfig(
        withSidebar(
            {
                title: '首页',
                themeConfig: {
                    search: {
                        provider: 'local',
                    },
                    outline: [2, 3], // 右侧目录显示 h2 和 h3
                },
                markdown: {
                    breaks: true,
                    config: (md) => {
                        let currentFile = '';
                        let currentFormula = '';

                        // 1. 拦截 render 方法，记录当前正在编译哪个 .md 文件
                        const originalRender = md.render.bind(md);
                        md.render = (src, env) => {
                            if (env?.relativePath || env?.path) {
                                currentFile = env.relativePath || env.path;
                            }
                            return originalRender(src, env);
                        };

                        // 2. 加载 KaTeX 插件
                        md.use((katexPlugin as any).default, {
                            strict: (errorCode: string, errorMsg: string) => {
                                console.warn(`\n📄 文件: ${currentFile}`);
                                console.warn(`⚠️ [${errorCode}] ${errorMsg}`);
                                console.warn(`👉 完整公式: ${currentFormula}\n`);
                                return 'warn';
                            },
                        });

                        // 3. 拦截数学公式渲染规则，记录当前正在处理的完整公式
                        for (const ruleName of ['math_inline', 'math_block']) {
                            const originalRule = md.renderer.rules[ruleName];
                            if (originalRule) {
                                md.renderer.rules[ruleName] = (tokens, idx, options, env, self) => {
                                    currentFormula = tokens[idx].content;
                                    return originalRule(tokens, idx, options, env, self);
                                };
                            }
                        }
                    },
                },

                vite: {
                    // 👇 新增以下配置以解决 dayjs 导出错误
                    optimizeDeps: {
                        include: ['dayjs', 'mermaid'],
                    },
                    ssr: {
                        noExternal: ['dayjs', 'mermaid', 'vitepress-plugin-mermaid'],
                    },
                    // 👆 新增结束
                    plugins: [
                        {
                            name: 'perf-markdown-title-hmr',
                            configureServer(server) {
                                server.watcher.on('change', (file) => {
                                    if (file.endsWith('.md')) {
                                        const siteDataModule = server.moduleGraph.getModuleById('\0@siteData');
                                        if (siteDataModule) {
                                            server.moduleGraph.invalidateModule(siteDataModule);
                                            server.reloadModule(siteDataModule);
                                        }
                                    }
                                });
                            },
                        },
                    ],
                },
            },
            {
                documentRootPath: 'docs',
                collapsed: true,
                useFolderLinkFromIndexFile: true,
                useTitleFromFileHeading: true,
                useFolderTitleFromIndexFile: true,
                removePrefixAfterOrdering: true,
                prefixSeparator: '-',
            },
        ),
    ),
    base: '/ML/',
    title: '我的文档',
    mermaid: {
        //mermaidConfig !theme here works for ligth mode since dark theme is forced in dark mode
    },
});
