# CONTEXT INDEX — xlxm-docs 知识库入口

> **AI 使用方式**：先读本页 → 用「三、按任务找文档」定位 → 只打开需要的文件。`archive/` 下为历史归档，默认**不要读**，除非要追溯改造前的架构。

## 一、三条硬规则（违反即返工）

1. **合规优先于一切**：任何改动先对照 `ctx-compliance.md` 第一、二节自查；发现风险必须指出问题并给修正建议，不得带病上线。
2. **每篇文章必须走写作流程**：硬门槛 8 条 + AI 痕迹自查，见 `ctx-writing.md` 第一、二节。缺任一条不发。
3. **变更必须回填**：架构/配置/内容策略的变更同步写进对应文档，并在本页「四、当前事实快照」更新受影响的事实；新增领域用下一个 `ctx-XXXX` 编号。
4. **「运营分析」是固定关键动作**：用户每 1–2 天触发一次，按 `ctx-0011.md` 六步执行——摘数据 → 判阶段与唯一瓶颈 → 只落 1–2 个最小步 → 四处回填。单轮不做大改、不越级（当前 S0）。

## 二、文档地图

| 文档 | 类别 | 何时读 | 关键词 |
|------|------|--------|--------|
| `ctx-plan.md` | 策略与路线 | 定选题、排优先级、看阶段目标与 Gate、查历史决策 | 定位、内容架构、P0–P3、Gate 0–3、增长路线、变现、站名沿革 |
| `ctx-compliance.md` | 合规（最高优先级） | 每次迭代、每篇文章、每次新增功能 | 红线 1–7、必查清单、YMYL、风险处置、命名、广告合规 |
| `ctx-writing.md` | 写作规范 | 写/改/译任何一篇文章之前 | 硬门槛、AI 痕迹、技术痕迹、数据来源、内链、发布流程 |
| `ctx-0008.md` | 运营数据 | 拉 GSC/AdSense 数据、授权、`ops.py` 用法 | OAuth、GSC、AdSense、快照、sitemap 提交、私有凭证 |
| `ctx-0009.md` | 运营日志规范 | 写每日运营分析日志 | ops 日志、按天文件、结论格式 |
| `ctx-0010.md` | 数据源（同花顺） | 取行情/财报/基金/期货数据样本、接 MCP/CLI/SDK | 同花顺、fuyao、REST 73 条、MCP 104 个、限流 429/4001、端内限制、复权口径、数据源凭证 |
| `ctx-0011.md` | 运营分析（关键动作 SOP） | 每 1–2 天做一次运营分析、判断阶段与瓶颈、定本轮最小步 | 关键动作、六步 SOP、S0–S3 阶段机、1000 PV 倒推、迭代单元、升级规则 |
| `archive/ctx-0001..0007.md` | 历史归档 | 仅追溯改造前架构（对应功能已删除） | 旧采集、旧子站、旧 CI、旧主题 |

## 三、按任务找文档

| 我要做… | 读 |
|---------|-----|
| 写一篇新文章 | `ctx-writing.md` 全篇 → `ctx-compliance.md` 第一、二节 → `ctx-plan.md` 第十二节（选题） |
| 判断某个表述是否违规 | `ctx-compliance.md` 第一节（红线）、第二节（清单） |
| 改站点配置 / SEO head / sitemap | `ctx-plan.md` 第十二节 P0 表 + 「四、当前事实快照」的 seo 行 |
| 做运营分析（每 1–2 天一次） | `ctx-0011.md` 全篇 → `ctx-0008.md`（拉数命令）→ `ctx-0009.md`（日志格式）→ `ctx-plan.md` 第十二节（阶段判据） |
| 拉运营数据 / 提交 sitemap | `ctx-0008.md`；命令速查见本页「五」 |
| 取行情/财报/基金/期货数据样本 | `ctx-0010.md`（接口清单、窗口与复权口径、端内限制）→ `ctx-writing.md` 第四节（标注方式） |
| 记录当日运营结论 | `ctx-0009.md` + 私密 `ops/YYYY-MM-DD.md` |
| 新增板块或页面 | `ctx-plan.md` 第三节（架构） + `ctx-writing.md` 第五节（frontmatter/侧栏） |
| 改导航、侧栏、首页组件 | `ctx-plan.md` 第十节最近一条 + 本页「四」的侧栏行；代码在 `docs/.vitepress/configs/config-zh.js`、`src/components/HomePortal.vue` |
| 查某个决策为什么这么定 | `ctx-plan.md` 第十节（合规记录时间线）、第九节（命名沿革） |

## 四、当前事实快照（随发布更新）

**站点**
- 站名：**金融茶馆**（2026-12-27 由「金融小馆」改名）；英文名 `Financial Teahouse`
- 定位：个人作品、非正式金融机构、不提供持牌服务；基于行情数据的纯技术分析 + 金融知识科普
- 域名 `xlxm.cn`（CNAME）；仓库 `github.com/xlxwhy/xlxm-docs`
- 技术栈：VitePress 1.6.3（Node 18）+ GitHub Actions Pages 部署 + Google AdSense（`ca-pub-6579111049316949`）

**内容**
- 五大板块各 1 篇概览 + 15 篇原创文章（股票 5、基金 5、期货 1、贵金属 1、数字货币 1、资讯专题 2）+ 1 篇「数据来源与计算口径」方法页（2026-12-29 新增）
- **板块页已升级为 pillar（2026-12-30）**：`stock/fund/futures/metal/crypto/index.md` 各 1675–1849 汉字，写板块共通的制度与算术（交易规则与往返成本、三种净值口径与场内外机制、结算价与风险度、盎司换算与四层价差、链结构与监管框架），科普总览页 1346→1730 汉字并新增「五个板块各自管什么」导览表
- **词面补强（2026-12-31）**：`fund/fund-basics.md` 新增「港股基金与 A 股基金差在哪」一节（渠道与额度 / 交易日历 / 汇率 / 交易与交收四层制度）+ 1 条 FAQ，标题描述纳入「港股基金」；汉字 3600→4375
- **词面补强（2027-01-01）**：`stock/volatility-std.md` 新增「波动率指数：VIX 与 VSTOXX 是另一套东西」一节（编制方法 + 历史/隐含对比表），标题描述关键词与 H1 补「波动率指数 / VIX / VSTOXX」；依据是 GSC 首条 pos 2.2 的真实 query
- 新增文章必须手工加入 `docs/.vitepress/configs/config-zh.js` 的 sidebar（列表页与首页卡片是自动的）
- 侧栏：`"/zh/finance/"` 为兜底键（覆盖科普总览 / 数据口径 / 专题），板块专属键优先命中；nav 已移除 AKShare 入口，数据工具仅在 `data-notes` 保留 1 条

**数据源（2026-12-29）**
- 取数口径仍以「新浪 + 腾讯双源比对」为准（`ctx-writing.md` 四）；同花顺金融数据 API（fuyao，REST 73 条 / MCP 104 个）作为第三源与能力扩展，详见 `ctx-0010.md`
- 同花顺 Key 存私密凭证 `E:\xfile\xdata\content\xlxm\credentials-ths.json`，**不落**知识库、公开仓库、文章与前端；`xdata/.gitignore` 已忽略 `content/xlxm/credentials*.json`
- 「端内专享」接口（个股/指数主力资金、筹码形态、新增概念、宽基 ETF 净流入、成交额预测、期货 F10、资讯事件库）普通 Key 取不到；`stock-basics`、`index-overview` 标注敬请期待

**SEO 现状（2026-12-30）**
- `config.js` 的 `transformHead` 统一注入 canonical / og / JSON-LD；hreflang **仅中文页**输出 `zh-CN` + `x-default`
- **en 站整体 `noindex,follow`**：不进 sitemap、不参与 hreflang；内容保留不删，恢复条件见 `ctx-plan.md` D2
- **语言切换死链已修（2026-12-30）**：`themeConfig.i18nRouting: false`，切换器由生成 `/en/zh/...`（404）改为跳 `/en/` 与 `/`（均为 200）；构建产物全站 1579 条站内链接复核，除 akshare 子站（CI 单独构建）外无死链
- sitemap：仅主站一条，29 URL（2026-12-30 部署后已刷新提交）；`/zh/` 重复首页归并到 `/`；首页条目的 `xhtml:link` 已剔除
- **首页 lastmod 已补（2026-12-31）**：VitePress 只给 md 页面输出 lastmod，`/` 长期为空；`sitemap.transformItems` 改为用全站最新 lastmod 回填。正文页 lastmod 源自 `lastUpdated: true`（git 提交时间），属真信号
- `document/akshare`（第三方文档镜像）整站 `noindex, follow`，其 sitemap 既不提交也不保留在 GSC
- GSC 收录（2027-01-01 复测）：`/finance/` 相关 23 条中文 URL **13/23（57%）**；Google 最后抓取仍为 `2026-12-30T10:51Z`，即 12-30 傍晚部署后 **2.5 天零抓取**；30 天展现 104→112、点击 0；首现 pos 2.2 的真实 query「vstoxx 波动率股指」→ `volatility-std`（5 展现 0 点击，着陆页原不含该主题）；「港股基金的定义及分类」仍 65 位；Gate 0（≥80%）未达成

**运营数据**
- 私密根目录 `E:\xfile\xdata\content\xlxm\`：根为凭证（`credentials.json`、`credentials-ths.json` 已就位）、`snapshots\` 为数据快照、`ops\` 为每日分析日志
- **运营节奏（2026-12-31 定）**：每 1–2 天一次「运营分析」关键动作，单轮只落 1–2 个最小步（流程见 `ctx-0011.md`）；终局目标 1000 PV/天（Gate 3），当前阶段 **S0 可索引化**，未过 Gate 0 前不碰广告位与结构
- `E:\xfile\xdata` 为 gitee **私密库**（2026-12-29 用户确认，暂按安全库处理）；已在 `.gitignore` 忽略 `content/xlxm/credentials*.json`，历史已提交的明文凭证**不做** git 历史重写

**已知遗留（非阻塞）**
- **外部信号缺位（2027-01-01）**：仓库 README 外链为 nofollow，直接权重≈0；真正的权重外链需用户本人账号（知乎 / 掘金 / 公众号）或第三方自然引链，属待决策项（见 `ctx-0011.md` 升级规则）
- ~~VitePress 语言切换器在 `/zh/...` 页生成 `/en/zh/...` 死链~~（2026-12-30 已修：`i18nRouting: false`）
- `docs/zh/site/contact.html` 内容偏单薄（缺 title，E-E-A-T 待补）
- 已删除旧 URL 保持 404，**不做承接**（2026-12-27 决策，见 `ctx-compliance.md` 三·补8）
- GitHub Actions：`deploy-pages` 偶发「找不到 github-pages 产物」竞态，重跑即可；`checkout@v3`/`setup-node@v3`/`configure-pages@v2` 有 Node20 弃用告警

## 五、命令速查

```powershell
# 本地构建（默认 node 为 v14，必须指定 18）
& "C:\Users\Administrator\.nvm\versions\node\v18.20.8\bin\node.exe" node_modules\vitepress\bin\vitepress.js build docs

# 运营 CLI（python 是 Store 占位符，用 py；访问 Google 需代理）
$env:HTTPS_PROXY='http://127.0.0.1:1080'
py bin/ops.py sitemap --submit --force     # 提交/刷新主站 sitemap（带合规自查）
py bin/ops.py sitemap --delete             # 删除主站之外的 sitemap
py bin/ops.py inspect --match /finance/    # 批量查收录，快照存私密 snapshots/
py bin/ops.py fetch --days 30              # 拉 GSC + AdSense 快照
```

## 六、术语

- **红线 1–7**：`ctx-compliance.md` 第一节，7 条不得触碰的底线（不荐股、不预测、不采集洗稿等）
- **红线 7**：技术分析只能做历史数据客观描述 + 指标原理与方法教学，禁止后市预测、目标价、买卖点位、交易信号
- **Gate 0–3**：增长阶段验收线，见 `ctx-plan.md` 第十二节
- **运营分析**：固定关键动作（每 1–2 天一次），六步 SOP 与阶段机见 `ctx-0011.md`；`S0` 可索引化 → `S1` 内容密度 → `S2` CTR 与会话深度 → `S3` 放量，只优化当前阶段
- **pillar / cluster**：每板块 1 篇枢纽长文 + 6–10 篇长尾，簇内互链
- **zh-only**：只做中文、不做英文对照的文章；en 站当前整体 noindex，不受影响
