# CONTEXT INDEX — xlxm-docs

## META
- repo: https://github.com/xlxwhy/xlxm-docs.git (owner xlxwhy)
- domain: xlxm.cn (CNAME); legacy refs xlxf.cn
- name: 聚合文档与资讯 → 「金融小馆」（个人作品、非正式金融机构，2026-12-27 定稿）；定位「基于行情数据的纯技术分析 + 金融知识科普」（见 ctx-plan.md 第九节）
- type: VitePress 1.6.3 static site + GitHub Actions Pages deploy + Google Adsense
- purpose: 原创金融科普 + 行情数据纯技术分析内容做 SEO 获取 Google 自然流量，Adsense 变现（详见 ctx-plan.md、ctx-compliance.md）
- lang: zh-CN (root locale active); en locale config exists but disabled in config.js
- update_rule: 后续开发凡涉及架构/配置/采集/CI/数据格式/约定的关键变更，必须同步归纳到对应 ctx-xxxx.md 并更新本索引；新增领域用下一个 ctx-xxxx 编号
- compliance_rule: 合规为最高优先级，每次迭代必须先对照 ctx-compliance.md 自查；发现合规风险必须明确指出问题并给出修正建议，不得带病上线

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
| ctx-plan | 金融博客重新定位实施计划 | finance blog, SEO, Adsense compliance, YMYL, roadmap, content architecture |
| ctx-compliance | 合规红线与迭代检查清单（最高优先级） | compliance, checklist, YMYL, red lines, risk audit, 合规自查 |

## QUICK FACTS
- build: `npm run i && npm run build && npm run build:document:{akshare,openai,vitejs,vitepress}`
- output: `docs/.vitepress/dist/` (sub-docs copied into `dist/document/<name>/`)
- CI node: 18.x; secrets: TENCENT_SECRET_ID, TENCENT_SECRET_KEY, GITHUB_TOKEN
- Adsense: ca-pub-6579111049316949 (slot 8705179855)
- collectors: `node src/{xinhua,wikipedia}/collect.js --latest=true --TENCENT_SECRET_ID=... --TENCENT_SECRET_KEY=...`（计划停用，见 ctx-plan.md）
- site_name: 金融小馆（个人作品、非正式金融机构）；已应用到 config.js、首页、关于页、免责声明
- i18n: locales root(zh-CN)/en(en-US)，head 内联脚本按 navigator.language 自动跳 /en/（首次访问且无 localStorage.jr_xg_lang 偏好），ThemeLayout 记录手动选择；英文内容在 docs/en/
- support: 支持作者页 docs/{zh,en}/site/support.md + 组件 src/components/SupportAuthor.vue；二维码已配置 `/image/weixin-me.jpg`(加好友) 与 `/image/weixin-pay.jpg`(微信支付打赏)，源文件在 docs/public/image/；合规边界见 ctx-compliance.md 三·补2
- status: 已落地 P0 合规与导航 + 五大板块 13 篇原创建模内容（详见 ctx-plan.md 第四节）；ctx-0001~0007 描述改造前原始架构，ctx-plan 为目标方案与落地状态
