# 站点重新定位：金融类博客（规划 + 落地状态）

## 一、目标与现状

**目标**：转型为金融博客（股票、基金、期货、贵金属、数字货币），**核心定位：基于行情数据对金融趋势进行纯技术分析 + 各类金融知识科普**，继续用 GitHub Pages 发布，接入 Google Adsense，靠搜索流量获得持续广告收益。
- 内容双主线：① 纯技术分析（指标原理、K线/图形、趋势识别方法、基于历史行情数据的复盘与解读，只讲方法与现象、不预测未来涨跌、不给买卖点位）；② 金融知识科普（概念、机制、估值、风险、工具）。
- **合规边界**：「趋势分析」须限定为历史行情数据的客观描述与方法教学，严禁写成「后市预测/买卖信号/操作建议」，详见 `ctx-compliance.md` 红线 7。

**现状可复用的资产**（无需推倒重来）：
- 域名 `xlxm.cn`、GitHub Pages 双 workflow、VitePress 1.6.3 主站与 `sitemap` / `robots.txt` 已就绪。
- Google Adsense 已接入：`ca-pub-6579111049316949`，`ads.txt` 已配置，`ThemeLayout.vue` 自动在页顶插广告，支持 `hideAdContent` 关闭。
- `<qrcode>` 分享海报、本地搜索、腾讯云翻译 TMT 等基础能力可用。
- `document/akshare/` 是金融数据接口文档，与定位高度相关，保留并作为「数据工具」栏目。

**两个必须正视的认知**：
1. 原 1200+ 篇采集新闻与第三方文档镜像原创度低，金融属 AdSense 的 YMYL 高审核领域，搬运/批量内容易被拒审或封号 → 已切断导航、sitemap、robots 收录（未物理删除）。
2. AdSense 没有「固定」收益，收入 = 有效流量 × RPM；只能靠原创内容的长期 SEO 积累趋近稳定。

## 二、核心策略

> 原创、可检索的金融知识/机制科普内容做 SEO 获取 Google 自然流量，以已接入的 Adsense 变现；合规与原创度优先于流量规模。

优先级：**内容合规 > 原创深度 > SEO 结构化 > 流量规模 > 广告位优化**。

## 三、内容架构（五大板块）

| 板块 | 目录 | 内容方向（原创为主） |
|------|------|----------------------|
| 股票 | `docs/zh/finance/stock/` | 基础概念、估值指标、市场规则 |
| 基金 | `docs/zh/finance/fund/` | 基金分类、指数基金与 ETF、费率与持仓 |
| 期货 | `docs/zh/finance/futures/` | 合约机制、保证金与杠杆、套保、风险 |
| 贵金属 | `docs/zh/finance/metal/` | 黄金定价逻辑、影响因素、参与工具 |
| 数字货币 | `docs/zh/finance/crypto/` | 区块链原理、钱包安全、合规科普（**避免交易引导/币种推广**） |

模板要点：frontmatter 含 `title`/`description`(SEO 摘要)/`keywords`/`date`；正文「概念→原理/算法→举例→风险提示→站内互链」；页脚固定「不构成投资建议」提示。写作规范（去 AI 痕迹、技术写作者痕迹、数据来源标注）统一见 `ctx-writing.md`，本节不再重复。

## 四、落地状态（2026-12-27 已完成 P0 合规与导航 + 初步填充）

**合规页**：
- `docs/zh/site/disclaimer.md` 重写：投资免责声明（不荐股/不预测/不承诺收益/加密合规）、版权纠错、广告说明。
- `docs/zh/site/about.md` 重写：金融博客定位与内容原则。
- `docs/zh/site/privacy.md` 顶部新增「第三方广告与 Cookie 说明（Google AdSense）」段，保留原通用正文。

**导航与首页**：
- `configs/config-zh.js`：`nav` 改为五大板块 + 数据工具(AKShare) + 关于；`sidebar` 按板块与站点信息分组。
- `config.js`：`title/description` 改为金融博客；sitemap 仅设 `hostname: 'https://xlxm.cn'`（旧 `sitemap.transformItems` 过滤已随历史内容物理删除而移除，见第十一节）。
- `docs/index.md`、`docs/zh/index.md`：移除 xinhua include，改为金融博客首页（板块入口 + 风险提示）。
- `docs/public/robots.txt`：仅 `Disallow: .js$`，声明主站与 akshare 两条 Sitemap（旧 Disallow 历史路径已随物理删除移除，见第十一节）。

**内容初步填充**（每语种 12 篇原创合规种子，含中英对应；复用 AKShare 文档）：
- 板块概览 5 篇：`docs/{zh,en}/finance/{stock,fund,futures,metal,crypto}/index.md`
- 科普文章 7 篇：`{stock/what-is-stock,stock/pe-pb,fund/fund-basics,fund/index-etf,futures/futures-basics,metal/gold-basics,crypto/crypto-basics}.md`（另含各板块互链）
- 数据工具沿用 `document/akshare/`（站内链接 `/document/akshare/document/tutorial.html` + `target="_self"`，见第十一节/三·补4）

**采集停用**：`.github/workflows/deploy-with-scheduler.yml` 注释 `schedule` 仅留 `workflow_dispatch`；`deploy-with-push.yml` 不变。

**历史内容处理（未删除）**：`docs/zh/news/`、`docs/zh/article/`、`docs/zh/document/`、`docs/en/` 保留在仓库，仅从导航/首页/sitemap/robots 下线，避免破坏性删除；后续可按需 git 归档移出 `docs/`。

## 五、后续阶段

| 阶段 | 目标 | 关键动作 |
|------|------|----------|
| P1 内容冷启动 | 30–50 篇原创 + 收录 | 扩充五大板块原创科普；~~GSC 验证~~（已完成，用户为拥有者）+ 提交 sitemap；按需拉取 GSC 数据选题 |
| P2 变现与放大 | 复审/放量 | ~~提交 AdSense 复审~~（已过审有数据，用户为拥有者）；优化广告位；按 GSC 长尾词补内容；加 Article/FAQPage JSON-LD |
| P3 稳定迭代 | 稳定流量收益 | 周更、旧文更新、AKShare 数据科普专题；监控 RPM 与合规 |

## 六、合规红线（金融/YMYL 高风险）

- 原创与实质价值：禁止采集、洗稿、AI 批量灌水；每篇需独立观点/计算/数据。
- 不做投资建议：不荐股、不预测涨跌、不承诺收益、不放「稳赚/翻倍/带单」表述；全站保留免责声明。
- 数字货币格外谨慎：仅技术与合规科普，禁止 ICO/交易所推广/挖矿/收益承诺；必要时该板块 `hideAdContent:true`。
- 页面完整性：标题/正文/关于/联系/免责/隐私入口齐全；无死链、无空页。
- 广告规范：不诱导点击、不伪装广告；保持 `ads.txt` 有效。
- 写作风格：去 AI 痕迹与原创痕迹要求见 `ctx-writing.md`（唯一权威）；合规边界为不得虚构亲历/数据、不得借「个人观点」写成预测或买卖建议，见 `ctx-compliance.md` 三·补7。

## 七、收益预期与风险

- **没有「固定」收益**：AdSense 按点击/展示计费，随流量波动，需数月积累。
- **最大风险是合规**：金融/加密内容是拒审与封号高发区；宁可少而精。
- **流量依赖 Google 搜索**：以 GSC 数据为准持续调整选题，不买低质流量。

## 八、本地构建说明
- 本地默认 `node -v` 为 v14，VitePress 1.6.3 需 Node 18+（CI 用 18.x）。可用 `/c/Users/Administrator/.nvm/versions/node/v18.20.8/bin/node.exe`。
- `npm run build` 含 `git fetch --unshallow`，本地完整仓库会报错；本地直接 `vitepress build docs` 即可。

## 九、站点命名（2026-12-27 定稿）
- **站名：「金融茶馆」（2026-12-27 二次调整，用户最终选定；此前为「金融小馆」）**
  - 定位补充：个人作品，不追求正式正规品牌；后续发布基于行情数据的纯技术分析 + 金融知识科普；**非正式金融机构、不提供持牌服务**。
  - 合规核查：Web 检索无同名金融/投顾站点，无重名冲突；名称无荐股/预测/收益/投顾暗示，不触碰红线。
  - 已应用到代码：`config.js`(SITE_NAME_ZH/EN、title/description)、`docs/index.md`、`docs/zh/index.md`、`docs/zh/finance/{,topics/}index.md`、`docs/zh/site/about.md`、`docs/zh/site/disclaimer.md`、`src/components/SupportAuthor.vue` 及 en 站对照文案；英文名由 `Jinrong Xiaoguan` 改为 `Financial Teahouse`。
  - 改名代价（已在决策时确认接受）：①「茶馆」为社交/休闲意象，会持续吸引「有没有票推荐/能否进群」类访客，需靠内容与免责声明反复纠正预期；② 语义紧邻「金融茶」（2023 年前后媒体密集报道的茶叶金融化炒作爆雷模式），存在负面联想；③ 通用词品牌可识别性弱，品牌词搜索会混入茶楼/茶饮意图。
- 曾推荐但未采用：「观数知势」（4 字，更贴合数据/趋势/科普定位，用户偏好「小馆」的轻量个人感）。
- 备选（均 4 字、合规）：「析数观势」（重数据分析）、「明数识势」（重科普启蒙）、「量价观微」（重技术面、偏窄）。
- 否决「金融客栈」：已存在同名投资咨询门户 `www.jrkz.com`（耀天投资咨询，含外汇/贵金属「操作指导、投资增值服务」），易混同且触碰「不暗示投资咨询」红线；「客栈」休闲意象弱化专业感、无 SEO 关键词。详见 `ctx-compliance.md`。
- 否决「微观金融」（2026-12-27）：系强既有术语，一指 Microfinance（普惠金融/小额信贷/MFI），二指「微观金融学」（投资学、公司金融等学科分支）；与本站「行情数据纯技术分析 + 科普」内容错配，导致受众与 SEO 定位混乱、术语误用削弱 E-E-A-T 专业感，且为通用学科词无法独占品牌；「微观」与「趋势分析」语义亦相悖。合规上无直接红线，但属定位风险。

## 十、合规检查记录（每次迭代必填）
| 日期 | 迭代内容 | 结果 | 风险与处置 |
|------|----------|------|------------|
| 2026-12-27 | P0 合规与导航 + 12 篇原创种子（每语种） | 通过（发现遗留风险） | 历史采集内容仍被构建发布、push workflow 仍构建非金融子站、crypto 页未关广告、命名与持牌机构重名 → 详见 `ctx-compliance.md` 第三节，待修正 |
| 2026-12-27 | 定位细化为「行情数据纯技术分析 + 科普」，定名「观数知势」 | 通过（新增边界提示） | 「趋势/技术分析」易滑向后市预测与买卖信号 → 新增红线 7 限定为历史数据与方法教学；站名已规避同名冲突与投顾暗示 |
| 2026-12-27 | 定名「金融小馆」（个人作品、非正式机构）并应用到代码 | 通过（无同名冲突） | 个人作品/非正式机构定位有助合规；仍须遵守红线 7：技术分析仅历史数据与方法教学，不预测涨跌、不给买卖点位 |
| 2026-12-27 | 中英文自动识别切换 + 微信加好友/小费支持页 | 通过（附合规边界） | 双语内容同步补齐合规声明；支持页按「非投顾/非服务对价」设计并关广告，详见 `ctx-compliance.md` 三·补2 |
| 2026-12-27 | 彻底删除旧站点残留内容与采集脚本 | 通过（遗留风险清零） | 历史采集内容不再构建发布、非金融子站移除、定时 workflow 删除；详见第十一节 |
| 2026-12-27 | SPA 广告切换合规逻辑 | 通过 | adsbygoogle.js 仅加载一次，按 route.path 重建广告位并单次 push；无重复 push/定时刷新，符合 AdSense 政策，见 `ctx-compliance.md` 三·补3 |
| 2026-12-27 | 数据工具改为站内链接 | 通过 | 移除 https://xlxm.cn 外链，改 /document/akshare/document/tutorial.html + target=_self，避免 SPA 404 与外链新标签，见 `ctx-compliance.md` 三·补4 |
| 2026-12-27 | 确认运营数据接入状态与授权方案 | 通过 | GSC 已验证（用户为拥有者）、AdSense 已过审有数据（用户为拥有者）；按需手动拉取、暂不定时；仅官方 API + 凭证不进公开仓库，见 `ctx-0008.md` |
| 2026-12-27 | 授权主动发布 sitemap | 通过（附合规前置） | 提交 sitemap 需 `webmasters` 读写 scope，写权限严格限定于 sitemap 提交/刷新，不做定时；crypto 页未设 `hideAdContent:true` 仍为待处理风险，建议先补再提交含加密页的 sitemap，见 `ctx-0008.md` 七 |
| 2026-12-27 | 运营脚本收敛为单一通用 CLI `bin/ops.py` | 通过 | 源码零密钥进公开仓库，凭证与快照入 `E:\xfile\xdata\content\xlxm\`（credentials.json 已就位）；子命令 auth/fetch/sitemap/api/note，新增需求优先扩展或走 api 通用调用，勿重复建脚本；`.gitignore` 忽略凭证文件名；提交 sitemap 前自动阻断含已下线历史内容的 sitemap，见 `ctx-0008.md` 八 |
| 2026-12-27 | 新增运营知识库（按天分析日志） | 通过 | 每日结论存私密 `E:\xfile\xdata\content\xlxm\ops\YYYY-MM-DD.md`（+ index.md/_template.md），由 `ops.py note` 生成骨架；规范见 `ctx-0009.md`，不含原始查询词/收益数值于公开仓库 |
| 2026-12-27 | AKShare 子站站内链接相对化 + 广告刷新 | 通过 | `document/akshare/.vitepress/config.ts` sidebar `base` 由绝对 `https://xlxm.cn/...` 改为相对 `/document/`，消除外链新标签/图标、恢复 SPA 导航使 `:key=route.path` 广告位随真实 PV 刷新；nav 跨应用跳主站加 `target=_self`+`noIcon`；Node18 构建验证通过，见 `ctx-compliance.md` 三·补5 |
| 2026-12-27 | 新增专题流 + 金融科普总览 + 首篇专题 | 通过 | 首页展示最近 10 个专题、nav 增「金融科普」「专题」入口；`docs/{zh,en}/finance/topics/` 存专题、`docs/{zh,en}/finance/index.md` 收拢零散科普文章；`docs/.vitepress/data/topics.data.mjs`（createContentLoader 按 frontmatter 自动按 lang/date 生成，新增专题无需手改首页/列表）+ `src/components/TopicStream.vue`；首篇「后量子密码与区块链钱包签名安全」纯技术科普设 `hideAdContent:true`；中英对等、Node18 构建 + 本地预览验证通过 |
| 2026-12-27 | 导航收敛为「金融科普」下拉 + 重设计首页 | 通过 | `configs/config-{zh,en}.js` 将股票/基金/期货/贵金属/数字货币收进「金融科普」下拉，nav 减至 5 项，「资讯专题」为独立一级入口；新增 `src/components/HomePortal.vue`（Hero + 资讯专题在前 + 金融科普五大板块卡片在后 + 工具入口 + 风险提示）与 `docs/.vitepress/data/articles.data.mjs`（createContentLoader 按 lang/section 自动聚合板块文章），三份首页 `<HomePortal />` 保持 `layout:doc` 以保留 `#doc-top` 广告位；文案统一：「按板块浏览」→「金融科普」、「专题」→「资讯专题」（中英对等，英文 Financial Education / Insights）；合规：无荐股/预测/收益承诺、数字货币标注仅技术科普、保留免责声明入口；Node18 构建 + 本地预览验证通过 |
| 2026-12-27 | 知识库新增「去 AI 痕迹 + 原创痕迹」通用写作要求 | 通过 | `ctx-compliance.md` 清单 #1 扩展并新增三·补7，`ctx-plan.md` 三模板要点/六合规红线同步；要求全站文章尽量去除套话、机械排比、空泛升华，适当增加真实可核验的亲算例子/来源日期/个人判断；强调原创痕迹须真实、不虚构数据或亲历，不借个人观点写成预测/买卖建议；本次仅更新知识库，未批量改写既有文章 |
| 2026-12-27 | crypto 板块补 `hideAdContent:true` 并刷新 sitemap | 通过 | 为 `docs/{zh,en}/finance/crypto/` 4 页补 `hideAdContent:true`，随 commit `ce1a7229` 部署验证线上 crypto 页无广告位后，经 `ops.py sitemap --submit --force` 刷新两条 sitemap（主站 43 URL 合规自查通过，akshare 子站）；GSC `lastSubmitted`/`lastDownloaded` 均更新至 2026-12-27T09:19Z；同步更新 `ctx-compliance.md`/`ops.py` 中 crypto 待处理表述为已解决 |
| 2026-12-27 | P0 可索引化（SEO head / 内链 / sitemap 去重 / akshare noindex / 广告位 SPA 修正 / ops.py inspect） | 通过（附遗留项） | 全站注入 canonical+hreflang+JSON-LD、板块页与文章页内链自动生成、主站 sitemap 42 URL 且剔除重复首页、`document/akshare` 整站 noindex 停止提交、广告位随真实 PV 重建；实测 `/finance/` 收录率 0%（非合规问题，属未部署+未被发现）；本地 Node18 构建通过，随后由用户发布上线；遗留：语言切换器在 `/zh/` 页生成 `/en/zh/...` 死链 |
| 2026-12-27 | P1 第一批 3 篇（股票簇 K 线/均线/波动率）+ hreflang 按页存在性输出 | 通过 | 三篇均 ≥1800 汉字、1 自算示例（标来源+取数日）、3 条 FAQ、≥3 内链、风险提示；红线 7 自查：只描述历史数据与算法，均线交叉/长上影明确写为「事后描述、不含预测信息」，无目标价/点位/信号；因新增文章为 zh-only，`config.js` 改为仅在对应语种页存在时输出 hreflang（有对应页的旧文输出不变，已验证 pe-pb 仍为 zh+en+x-default），sitemap 42→45；本地 Node18 构建通过 |
| 2026-12-27 | P1 首批 3 篇部署上线 + sitemap 刷新 + 收录复测 | 通过 | run #297 因 `deploy-pages` 读取产物元数据竞态失败（artifact 实际已上传成功，属 GitHub 侧抖动），重新触发 run #298 成功；3 页线上 200、canonical 正确、无错误 en hreflang；sitemap 提交 45 URL；`/finance/` 收录 1/33（前基线 0/30），Google 已抓取 `/zh/finance/crypto/`（2026-12-27T10:33Z），Gate 0（≥80%）尚未达成 |
| 2026-12-27 | en 站 noindex + 取消 en hreflang + sitemap 剔除 en | 通过 | 依据 GSC 28 天页面级数据：`/en/*` 展现 0、点击 0、未被收录，机会成本为零；内容为中文直译属 thin，故 noindex 而非删除；zh 页 hreflang 仅保留 zh-CN + x-default（指向 noindex 页属无效信号）；sitemap 45→24 |
| 2026-12-27 | 撤销旧链承接页 + `ops.py sitemap --delete` | 通过 | 决策：不刻意承接旧链接流量，已删除 30 个承接页与生成器 `bin/gen-legacy-redirects.mjs`，旧 URL 维持 404；`ops.py sitemap` 新增 `--delete`（判据：除主站 sitemap 外全部删除），已清掉 openai/vitepress/vitejs 三条失效 sitemap，并随后删除 akshare 子站 sitemap（该子站整站 noindex，sitemap 既不提交也不保留，避免 GSC 出现「已提交但被 noindex 排除」噪声） |
| 2026-12-27 | 站名由「金融小馆」改为「金融茶馆」 | 通过（附定位风险） | 全站中英文案、`SITE_NAME_ZH/EN`、`SupportAuthor.vue` 共 13 处已同步；英文名改 `Financial Teahouse`。合规上无红线（无持牌暗示、无同名冲突），但「茶馆」社交意象易招来荐股/进群类预期，语义紧邻「金融茶」炒作爆雷词，已记入第九节作为长期需守的边界 |
| 2026-12-27 | P1 第二批 3 篇（基金簇：费率/跟踪误差/折溢价） | 通过 | 三篇均 ≥1700 汉字、真实自算示例（510300 净值 + 沪深300 指数，78 个交易日，标来源与取数日）、3 条 FAQ、≥6 内链、风险提示；红线 7 自查：折溢价篇明确写「不把折溢价当估值信号、不用于择时」，跟踪误差篇不对具体产品做能力归因；费率篇的费率数值标为「示意档位，实际以基金合同/招募说明书为准」，未虚构产品费率；510300 仅作公开数据样本并声明不评价不推荐 |

| 2026-12-29 | 内容质量批 + 导航/侧栏收敛 + 发布复测 | 通过（附遗留项） | ① `/zh/finance/` 225→1346 字 pillar；② 7 篇 509–620 字基础篇重写至 ≥1500 汉字（自算示例/表/FAQ 齐备）；③ 新增 `docs/zh/finance/data-notes.md` 口径页，14 处 AKShare 文末内链改站内，nav 与首页仅留 1 条取数入口；子站 nav「资讯首页」→「金融茶馆首页」、删冗余「Document」项；④ 新增专题「美古冲突事件对市场的影响有多大」（七次事件窗口，道指 5784 根、黄金 2586 根日线自算）；⑤ 新增 `"/zh/finance/"` 兜底侧栏；⑥ 首页主按钮悬停由「整体 opacity」改为「底色切换」（原写法会把白字一起冲淡，对比度不达标）。发布后：sitemap 29 条已刷新、收录 12/23（52%）、Google 抓取仍停在 12-27。依据见 `ctx-compliance.md` 三·补9；遗留：五篇板块概览仍薄（96–225 字）、站点级权重为最短板 |
| 2026-12-30 | 板块页 pillar 化 + 语言切换死链修复 + 运营数据复拉 | 通过 | ① 五个板块页由 174–385 字加厚至 1675–1849 汉字，写「板块共通的制度与算术」（A 股交易规则与往返成本算例、三种净值口径与场内外机制、结算价/风险度/成交量双边口径、盎司换算与四层价差、链结构与属地监管），均含 3 条 FAQ、口径声明与风险提示；科普总览 1346→1730 字并加「五个板块各自管什么」导览表；② `i18nRouting: false` 修掉全站 `/en/zh/...` 死链（P0 #6 关闭）；③ 数据面：GSC 30 天 15 行、金融页 0 展现 0 点击，收录 12/23 未变，12-28 起 Google 未再抓取。红线 7 自查：新增内容全为制度、算法与单位换算，无涨跌预测/目标价/买卖点位/交易信号；数字货币页维持 `hideAdContent`，监管表述引用 2021-09 十部门通知原文口径 |
| 2026-12-31 | 定义「运营分析」为固定关键动作（`ctx-0011.md`）+ 第 3 次数据复测 | 通过（站点零变更） | 本轮不改站点，只定流程与判阶段：六步 SOP、S0–S3 阶段机（当前 S0）、1000 PV/天倒推模型、每轮 1–2 个迭代单元与「连续 3 轮同瓶颈无变化即升级策略」规则；数据面收录 12→13/23（57%），Google 12-30T10:51Z 恢复抓取但 3 天仅 1 个 URL；红线 1/2/3/7 无涉（未改内容） |
| 2026-12-31 | 运营分析 SOP 首次执行（2 单元：词面命中 + lastmod） | 通过 | ① `fund-basics` 新增「港股基金与 A 股基金差在哪」一节（渠道与额度/交易日历/汇率/交易交收四层制度）+ 1 条 FAQ，title/description/keywords 纳入「港股基金」，汉字 3600→4375；依据是 GSC 唯一真实长尾词「港股基金的定义及分类」落地该页、排名 65；② sitemap `transformItems` 为首页条目补全站最新 lastmod（此前 `/` 无 lastmod）；③ 推翻「已收录页缺内链」的判断：`fund-basics` 已被 7 处正文引用 + 自动列表，内链非瓶颈；④ commit `9e74bde9` 部署 run `52800738396` success，线上 title/description/正文/sitemap 逐项核验通过，sitemap 29 URL 已刷新。红线 7 自查：新增内容仅制度与口径，无预测/点位/产品评价；crypto `hideAdContent` 维持 |
| 2027-01-01 | 运营分析第 2 轮（A 词面 + C 分发，抓取瓶颈升级为策略问题） | 通过（附待决策项） | ① 数据：GSC 展现 104→112、点击仍 0、收录仍 13/23；首现 pos 2.2 真实 query「vstoxx 波动率股指」→`volatility-std`（5 展现 0 点击），着陆页原文不含 VSTOXX，判为意图不匹配；② 上轮判据 1 失败（12-30T17:17Z 部署后 2.5 天零抓取），抓取瓶颈连续 4 轮无改善，按 `ctx-0011.md` 升级规则转策略问题；③ 执行：`volatility-std` 增「波动率指数：VIX 与 VSTOXX 是另一套东西」+ 对比表 + 口径行，标题/描述/关键词/H1 补词；新增 `README.md` 与 `package.json`（name/description/homepage/repository，原为 `vuepress-demo` 空描述）；④ commit `e3caa4dc` → run `53156374730` success，线上逐项核验通过，sitemap 首页与 volatility-std lastmod 均更新为 2027-01-01T15:07:38Z（证明 12-31 的 lastmod 修复生效）。红线 7 自查：波动率指数编制方法摘要，明确「不说明涨跌方向」，未引点位；README 声明与站内口径一致 |

## 十一、旧站点残留清理（2026-12-27 完成）
- 目标：彻底删除旧「聚合文档与资讯」站点残留，仅保留新金融博客 + AKShare 数据工具，解决编译慢与合规遗留风险。
- 已删除目录/文件：
  - `docs/zh/news/`(1617 md, 36M)、`docs/zh/article/`(6)、`docs/zh/document/`(2)、`docs/en/news/`(1)
  - `docs/public/{xinhua,wikipedia,temp,photo}/`（约 35M 缓存与旧工具）
  - `document/{openai,vitejs,vitepress}/`（非金融子站，保留 `document/akshare/`）
  - `src/{google,wikipedia,xinhua,translate,sites,helper,http}/`（旧采集脚本，保留 `src/components/`）
  - `.github/workflows/deploy-with-scheduler.yml`（已停用的定时采集）
  - `docs/.vitepress/{dist,cache}/`（旧构建产物）
- 同步清理：`deploy-with-push.yml` 仅保留 `build:document:akshare`；`package.json` 移除 collect:* 与非金融 build:document:*；`robots.txt` 仅留主站+akshare sitemap；`config.js` 移除 sitemap 过滤（全站均为合规内容）。
- 效果：主站 `vitepress build docs` 从约 8 分钟降至 **8.86s**；sitemap 37 个 URL；`document/akshare` 子站构建 26.41s 正常。
- 合规遗留风险（历史采集内容仍被构建发布、push workflow 构建非金融子站等）随之全部消除。

## 十二、增长与变现路线（2026-12-27 规划，分阶段 Gate）

> 第五节 P1–P3 为粗粒度阶段；本节是可执行的分阶段路线，顺序不可颠倒。
> 每轮怎么跑（摘数 → 判阶段与瓶颈 → 只落 1–2 个小步 → 四处回填）见 `ctx-0011.md`；本节只定义阶段目标与判据。

**收益模型**：`收益 = 搜索展现 × CTR × 落地页 PV × 广告展示率 × eCPM ÷ 1000`。
**基线证据**（`ops/2026-12-27.md`）：近 30 天 GSC 展现 98 / 点击 0，且展现全部来自已下线的历史页；`/zh/finance/*` 零曝光；sitemap `indexed=0`；AdSense 全年 0 展示 0 收益。
→ 当前瓶颈在**收录**，不在内容数量、更不在广告位；在「有点击」之前做任何广告优化都是零收益。

### P0 可索引化（当前最高杠杆）——2026-12-27 已全部落地并部署上线
| # | 动作 | 落点 |
|---|------|------|
| 1 | ✅ 收录体检：`ops.py inspect`（URL Inspection API）批量查收录，实测 `/finance/` 30 条 URL **收录率 0%**（多为「Google 无法识别此网址」），快照 `snapshots/index_status_20261227.json` | `bin/ops.py` |
| 2 | ✅ `transformHead` 统一注入 canonical、hreflang（zh-CN↔en↔x-default）、og/twitter、JSON-LD（文章 `Article`，其余 `WebSite`）；`/zh/` 与 `/` 重复页 canonical 归并到 `/` 并从 sitemap 剔除（42 URL） | `docs/.vitepress/config.js` |
| 3 | ✅ 内链自动化：板块页 `<SectionArticles section="x" />`、文章页 `#doc-footer-before` 注入「相关阅读」，均由 `createContentLoader` 数据生成（替代手写列表） | `src/components/{Section,Related}Articles.vue`、`ThemeLayout.vue` |
| 4 | ✅ sitemap 去重 + robots 只声明主站一条；`document/akshare` 整站 `noindex, follow`（重复镜像，不再提交其 sitemap） | `config.js` / `robots.txt` / `document/akshare/.vitepress/config.ts` |
| 5 | ✅ 广告位 SPA 重建：`ThemeLayout.vue` 加 `:key="'top-' + route.path"`；`GoogleAdsense.vue` 去掉模板内重复引脚本，改为 `onMounted` 单次 push + status 守卫 | `src/components/*.vue` |
| 6 | ✅ 语言切换死链（2026-12-30 修复）：`themeConfig.i18nRouting: false`，切换器只跳各语言首页（`/en/`、`/`，均 200），不再拼出 `/en/zh/...`；构建产物 1579 条站内链接复核，除 akshare 子站（CI 单独构建）外无死链 | `docs/.vitepress/config.js` |

**Gate 0**：sitemap 重新提交后，`/zh/finance/*` 收录率 ≥80%，且 GSC 出现 ≥1 条金融相关 query 的展现。

### P1 内容集群（决定流量天花板：15 篇 → 40 篇）
- 选题三条线：① 概念与口径长尾（PE 三种口径、ETF 折溢价、保证金怎么算…）；② **AKShare 公开数据的历史统计 + 方法演示**（红线 7 允许：历史数据客观描述 + 方法教学，每篇标数据来源与抓取日期）；③ 工具/口径类（三张表勾稽、指数编制与调仓、费后收益计算，易获外链）。
- 集群结构：每板块 1 篇 pillar（1500–2500 字，即 hub 页正文）+ 6–10 篇长尾（1200–2000 字），簇内互链。
- 单篇硬门槛与 AI 痕迹自查：见 `ctx-writing.md` 第一、二节（8 条门槛 + 词表式自查），此处不重复。
- 中英策略：**zh 优先**，en 仅对 pillar 做人工级翻译，避免机翻痕迹拖累 E-E-A-T。
- **进度**：
  - 2026-12-27 第一批 3 篇（股票簇）**已上线**（commit `ed0f59a`，run #298）：`docs/zh/finance/stock/{kline-volume,ma-lag,volatility-std}.md`，汉字数 1807/1950/2038，均含 1 个自算示例（新浪财经 sh000001 日 K，2026-09-11~12-25，取数日 2026-12-27）、3–4 张自制表、3 条 FAQ、6 条站内内链、风险提示，无预测/点位。线上已验证 3 页 200、canonical 正确、无错误 en hreflang；sitemap 已刷新提交（45 URL）。
  - 数据校验（发布前）：同一接口两次抓取零差异；与腾讯行情交叉验证重叠 30 个交易日 OHLC 全一致；70 个交易日无周末日期，断档与中秋/国庆休市吻合；文中 48 个数值全部脚本断言通过。
  - 因 3 篇为 zh-only，`transformHead` 已改为**仅在对应语种页面真实存在时**输出 hreflang（避免把 en 版指向 404）；有对应页的旧文输出不变，sitemap 由 42 条增至 45 条。
  - 下一批：基金簇 3 篇（费率与费后收益、跟踪误差、折溢价）→ 期货簇 3 篇（保证金与强平线计算、基差、展期）→ 回填 stock pillar（`stock/index.md` 正文加厚）。
  - 2026-12-27 第二批 3 篇（基金簇）已完成待发布：`docs/zh/finance/fund/{fee-after-cost,tracking-error,premium-discount}.md`，汉字 1840/1733/1915，3 条 FAQ、6–8 条内链。数据全部为真实自算：510300 单位净值（新浪基金净值接口）+ 沪深300 指数（sh000300）2026-09-01~12-25 共 78 个交易日；跟踪误差 20 日年化 0.29%、60 日 0.23%；折溢价 78 日均值 −0.037%、中位数绝对 0.074%、极值 −0.380%(11-26)/+0.539%(11-27)。费率篇的费率档位明确标为「示意档位，非具体产品」。
  - **Gate 0 进展（2026-12-29 发布后）**：`/finance/` 23 条 URL 收录 **12/23（52%）**（12-27 为 1/33，基线 0/30）；已收录集合未变，线上最后抓取停在 `2026-12-27T20:43Z`，属新站抓取预算不足。快照见 `snapshots/index_status_20261229.json`。

**Gate 1**：累计 ≥40 篇合规内容；GSC 30 天点击 ≥50，且 ≥10 个 query 有展现。

### P2 点击率与会话深度（同流量下倍增收益）
1. 对位置 5–20、展现 ≥30 的页重写 title/description，观察 28 天 CTR。
2. 会话深度：相关阅读、系列导航、专题聚合、站内搜索落地页 → 目标 PV/UV ≥1.5。
3. 广告结构：长文第 2 屏加 in-article 单元、文末加单元，做 2 周 AB 对照 RPM；顶部单元保留但监测误点；crypto/合规/支持页继续 `hideAdContent`。
4. 移动端速度与 CLS（中文金融长尾多为移动端）。

**Gate 2**：30 天点击 ≥300、PV/UV ≥1.5、AdSense 出现稳定非零收益。

### P3 放量、复利与多元
1. 周复盘机制：`ops.py` 周报（GSC page 级 + AdSense page 级），按「展现→CTR→PV→RPM」四段定位瓶颈，结论写 `ops/`。
2. 旧文加厚优先于新写：每季把位置 11–30 的页补数据/FAQ/内链。
3. 数据专题模板化复用（换品种/周期），但每篇必须有独立分析，**严禁纯程序化换标题**（YMYL 最大雷区）。
4. 白帽分发：GitHub 仓库说明、知乎/掘金等平台摘要 + 回流链接；AKShare 数据工具教程页可自然获链。
5. 变现多元暂缓：Ezoic/Mediavine 门槛约 10 万 PV/月，未达标前只提升 eCPM 与题材，不接第三方广告网络。

**Gate 3**：稳定 1000+ PV/天，收益进入可预测区间，按月复盘 RPM 与合规。

### 待决策项
- **D1 AKShare 文档镜像（2026-12-29 已执行）**：整站 `noindex`、不进 sitemap；主站 nav 与文末内链已移除，仅 `data-notes` 保留 1 条取数入口。替代方案「数据说明 + 原创示例」页已落地为 `docs/zh/finance/data-notes.md`（口径登记，非 AKShare 接口教程）。
- **D2 en 版本（2026-12-27 已决策并执行）**：en 全站 `noindex,follow` + 移出 sitemap + 取消指向 en 的 hreflang；内容保留不删。依据：GSC 近 28 天 `/en/*` 展现 0、点击 0 且未被收录（机会成本为零），内容为中文页逐句直译（篇幅约为中文 1/5、无本地化、无独立 FAQ），YMYL 下属 thin 页会拉低站点级质量评估。恢复索引的量化门槛：单页 28 天展现 ≥30 且 CTR>0，或该英文主题确认有明确检索需求，再做人**人工级翻译 + 本地化**后逐页放开。
- **D3 产能**：每周 5 篇是成败变量；人力不足则降为每周 2 篇、每篇 2500 字 + 数据图，宁少勿滥。

### 预期与风险
- 中文金融内容 RPM 约 $1–3/1000 PV 属正常，1000 PV/天 ≈ 每月数十美元量级；收益在流量起量前近似为零，需按此设定投入预期。
- 合规仍是最大风险：程序化数据页、批量 AI 内容、任何「预测/点位/收益」表述都可能触发拒审或封号。

