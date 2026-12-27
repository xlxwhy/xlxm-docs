# CONTEXT INDEX — xlxm-docs

## META
- repo: https://github.com/xlxwhy/xlxm-docs.git (owner xlxwhy)
- domain: xlxm.cn (CNAME); legacy refs xlxf.cn
- name: 聚合文档与资讯 (Aggregated Docs & News)
- type: VitePress 1.6.3 static site + Node.js CommonJS news collectors + GitHub Actions Pages deploy
- purpose: 聚合第三方开源技术文档 + 双语(中/英)每日资讯，Google Adsense 变现
- lang: zh-CN (root locale active); en locale config exists but disabled in config.js
- update_rule: 后续开发凡涉及架构/配置/采集/CI/数据格式/约定的关键变更，必须同步归纳到对应 ctx-xxxx.md 并更新本索引；新增领域用下一个 ctx-xxxx 编号

## DOMAIN MAP
| id | domain | keywords |
|----|--------|----------|
| ctx-0001 | 项目总览与目录架构 | overview, structure, tech-stack, directory, nav, sidebar |
| ctx-0002 | 站点配置与主题组件 | vitepress config, config-zh, config-en, theme, Vue, Adsense, qrcode, frontmatter, search, sitemap |
| ctx-0003 | 子文档聚合机制 | document/*, sub-docs, base path, build-document.sh, akshare, openai, vitejs, vitepress |
| ctx-0004 | 资讯采集与翻译 | collect.js, xinhua, wikipedia, google, Tencent TMT, translate, latest.json, cache, content.md |
| ctx-0005 | CI/CD 与部署 | workflow, deploy-with-push, deploy-with-scheduler, cron, secrets, GitHub Pages, daily commit |
| ctx-0006 | 内容数据与静态资源 | docs/zh, news format, public, ads.txt, robots.txt, photo.html, include |
| ctx-0007 | 脚本命令与工具约定 | package.json scripts, helper, AxiosRequest, FormatHelper, minimist argv, conventions, pitfalls |

## QUICK FACTS
- build: `npm run i && npm run build && npm run build:document:{akshare,openai,vitejs,vitepress}`
- output: `docs/.vitepress/dist/` (sub-docs copied into `dist/document/<name>/`)
- CI node: 18.x; secrets: TENCENT_SECRET_ID, TENCENT_SECRET_KEY, GITHUB_TOKEN
- Adsense: ca-pub-6579111049316949 (slot 8705179855)
- collectors: `node src/{xinhua,wikipedia}/collect.js --latest=true --TENCENT_SECRET_ID=... --TENCENT_SECRET_KEY=...`
