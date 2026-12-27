# CONTEXT INDEX — xlxm-docs

## META
- repo: https://github.com/xlxwhy/xlxm-docs.git (owner xlxwhy)
- domain: xlxm.cn (CNAME); legacy refs xlxf.cn
- name: 聚合文档与资讯 → 「金融茶馆」（原「金融小馆」，2026-12-27 改名；个人作品、非正式金融机构）；定位「基于行情数据的纯技术分析 + 金融知识科普」（见 ctx-plan.md 第九节）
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
| ctx-0008 | 运营数据获取与授权（AdSense + Search Console） | adsense, search-console, gsc, api, oauth, refresh-token, 运营数据, 授权 |
| ctx-0009 | 运营知识库与按天分析日志规范 | ops-log, 运营知识库, 每日分析, 日报, conclusion |
| ctx-plan | 金融博客重新定位实施计划 | finance blog, SEO, Adsense compliance, YMYL, roadmap, content architecture, 增长路线, Gate, 收录, 变现 |
| ctx-compliance | 合规红线与迭代检查清单（最高优先级） | compliance, checklist, YMYL, red lines, risk audit, 合规自查 |

## QUICK FACTS
- build: `npm run i && npm run build && npm run build:document:akshare`（主站 ~9s，akshare 子站 ~26s）
- output: `docs/.vitepress/dist/`（akshare 子站拷入 `dist/document/akshare/`）
- CI node: 18.x；仅 `.github/workflows/deploy-with-push.yml`；Adsense: ca-pub-6579111049316949 (slot 8705179855)
- 旧采集脚本/定时 workflow/非金融子站已删除，见 ctx-plan.md 第十一节
- site_name: 金融茶馆（原「金融小馆」，2026-12-27 改名；个人作品、非正式金融机构）；已应用到 config.js、首页、关于页、免责声明、支持作者组件（中英对照）
- i18n: locales root(zh-CN)/en(en-US)，head 内联脚本按 navigator.language 自动跳 /en/（首次访问且无 localStorage.jr_xg_lang 偏好），ThemeLayout 记录手动选择；英文内容在 docs/en/
- support: 支持作者页 docs/{zh,en}/site/support.md + 组件 src/components/SupportAuthor.vue；二维码已配置 `/image/weixin-me.jpg`(加好友) 与 `/image/weixin-pay.jpg`(微信支付打赏)，源文件在 docs/public/image/；合规边界见 ctx-compliance.md 三·补2
- status: 已落地合规/导航/中英文 i18n/支持作者/二维码配置，并彻底删除旧站点残留内容（2026-12-27）；主站构建 8.86s（原约 8 分钟）。ctx-0001~0007 为改造前历史架构归档（对应内容已删除），当前有效状态以 ctx-plan、ctx-compliance 及本索引为准
- ops_data: xlxm.cn 已在 GSC 验证（网域属性 `sc-domain:xlxm.cn`，用户为拥有者）、ca-pub-6579111049316949 已通过 AdSense 审核（账号 READY、可拉取报告，用户为拥有者；当前 0 收益/0 流量）；按需手动拉取分析、暂不定时；另授权按实际情况主动向 GSC 提交/刷新 sitemap（需 webmasters 读写 scope）；授权获取与合规边界见 ctx-0008.md
- ops_log: 运营分析结论按天记录在私密目录 `E:\xfile\xdata\content\xlxm\ops\`（`YYYY-MM-DD.md` + index.md + _template.md），由 `bin/ops.py note` 生成骨架；规范见 ctx-0009.md
- seo: 主站 `config.js` 的 `transformHead` 统一注入 canonical / hreflang(zh-CN↔en↔x-default) / og / JSON-LD（文章 Article、其余 WebSite）；`/zh/` 与 `/` 内容重复，canonical 归并到 `/` 并从 sitemap 剔除（主站 sitemap 42 URL）；板块页文章列表与文章页「相关阅读」由 `createContentLoader` 数据自动生成（`SectionArticles.vue` / `RelatedArticles.vue`）；`document/akshare` 第三方文档镜像整站 `noindex, follow`、不再提交其 sitemap
- index_status: 2026-12-27 用 `ops.py inspect` 实测 `/finance/` 30 条 URL **收录率 0%**（多为「Google 无法识别此网址」，少数「已发现-尚未编入索引」），是当前增长瓶颈；快照 `snapshots/index_status_20261227.json`
- private_dir: 私密根目录 `E:\xfile\xdata\content\xlxm\` 分区——根：凭证（client_secret.json / credentials.json〔已就位〕）；`snapshots\`：数据快照（gsc_*.json / adsense_*.json）；`ops\`：每日分析日志（见 ops_log）；运营脚本收敛为单一通用 CLI `xlxm-docs/bin/ops.py`（auth/fetch/sitemap/api/note 五子命令，源码零密钥，新增需求优先扩展它或用 `api` 通用调用，勿重复建脚本，见 ctx-0008.md 八）；xlxm-docs/.gitignore 已忽略凭证文件名；注意 E:\xfile\xdata 为 gitee 仓库（gitee.com/xlxdata/xdata），须防 git add 误提交凭证
