# ctx-compliance | 合规红线与迭代检查清单（最高优先级）

## 定位
合规是本站的**重中之重**，高于流量、功能与上线速度。金融内容属 Google AdSense 的 YMYL（Your Money or Your Life）高审核领域，也受金融监管与内容法规约束。

**强制流程**：每一次迭代（无论新增板块、页面、采集脚本、导航或标题）都必须先对照本清单自查；**发现任何合规风险，必须明确指出问题所在并给出可执行修正建议**，不得带病上线。

## 一、不可触碰的红线
1. 不荐股、不推荐具体基金/期货/币种/标的，不评价具体证券的买卖价值。
2. 不预测涨跌、不给买卖点位、不承诺收益、不出现「稳赚/翻倍/带单/跟投/保本」等表述。
3. 不采集、洗稿、批量搬运或 AI 灌水第三方财经资讯；不做全文转载。
4. 数字货币仅作技术与合规科普：禁止 ICO、交易所推广、挖矿、收益产品、代币营销。
5. 不提供无资质的持牌金融服务印象（投资咨询、代客理财、行情喊单、收益测算工具）。
6. 不接不受信任的广告、不诱导点击、不伪装广告为内容。
7. **纯技术分析的边界**：行情数据/趋势/K线/指标内容只做「历史数据的客观描述 + 指标原理与方法教学 + 复盘示例」，严禁写成「后市将涨/跌、目标价、买卖点位、入场/离场提示、交易信号」。示例数据须标注来源与日期，且注明「仅作方法演示，不构成投资建议」。

## 二、每迭代必查清单
| # | 检查项 | 合格标准 |
|---|--------|----------|
| 1 | 内容原创性 | 原创科普，有独立观点/计算/机制解释；无采集全文、无洗稿 |
| 2 | 投资建议 | 无标的推荐、无涨跌预测、无收益承诺、无操作指导 |
| 3 | 免责声明 | 每篇金融文章含「不构成投资建议」提示；`/zh/site/disclaimer` 完整 |
| 4 | 数字货币 | 仅技术/合规科普，无交易引导；该板块建议 `hideAdContent:true` |
| 5 | 数据准确性 | 指标公式/机制表述准确；不引用未经核实的实时行情数据 |
| 6 | 站内互链与入口 | 关于/联系/免责/隐私入口可访问，无死链、无空页 |
| 7 | 收录范围 | `sitemap` 仅含合规页；`robots.txt` 屏蔽非金融与历史内容；历史内容不构建进产物 |
| 8 | 广告合规 | `ads.txt` 有效；广告位不遮挡、不诱导；加密/高风险页谨慎投放 |
| 9 | 命名与定位 | 名称/标题不暗示持牌金融服务，不与他方持牌机构重名混同 |
| 10 | 隐私与 Cookie | 保留 Google AdSense 第三方 Cookie 说明与隐私条款 |
| 11 | 技术分析边界 | 仅历史数据描述与方法教学；无后市预测、目标价、买卖点位、交易信号；示例标来源与日期 |

## 三、合规风险自查（2026-12-27；前 4 项已随残留清理与定名解决）

| 风险 | 状态 | 处置 |
|------|------|------|
| 历史采集内容仍被构建发布 | **已解决** | 2026-12-27 删除 `docs/zh/news/` 等全部旧内容，不再参与构建 |
| push workflow 仍构建非金融子站 | **已解决** | `deploy-with-push.yml` 仅保留 `build:document:akshare` |
| 站点名称与他方投资咨询门户重名（「金融客栈」） | **已解决** | 定名「金融小馆」，无同名冲突 |
| 免责声明/隐私 git lastmod 偏旧 | 非阻塞 | 合规页已重写，时间戳随提交刷新 |
| **数字货币页展示广告** | **待处理** | `docs/zh/finance/crypto/` 页面未设 `hideAdContent`，AdSense 对加密内容审核严格 → 为 crypto 板块（中/英）页面 frontmatter 加 `hideAdContent:true` |

## 三·补、个人作品定位的合规含义（2026-12-27）
- 「金融小馆」为个人作品、非正式金融机构，明确不提供持牌服务——**有利于**规避「暗示持牌金融服务」红线，已在首页/关于/免责声明声明。
- **但个人作品不豁免 YMYL 与 AdSense 审核**：Google 对金融内容的原创性、准确性、免责声明要求不因「个人」而降低；后续发布技术分析时仍必须严守红线 7（历史数据与方法教学，不预测涨跌、不给买卖点位/交易信号），否则仍有拒审或封号风险。

## 三·补2、微信加好友与小费功能的合规边界（2026-12-27，本次迭代自查）
- **风险**：金融/技术分析站点上「加微信 + 打赏」极易被解读为「付费投顾/带单/进收费群/有偿荐股」，触碰红线 1/2/5，也是 AdSense 与金融监管的高危组合。
- **已采取的合规设计**（`src/components/SupportAuthor.vue` + `docs/{zh,en}/site/support.md`）：
  - 微信定位为「内容勘误/技术交流/合作」，明确写明**不提供投资咨询、不荐股、不带单、不建收费群**。
  - 打赏定位为「自愿支持创作、金额随意」，明确**不换取任何分析/建议/服务、不构成服务对价**。
  - 支持页 `hideAdContent:true`（不放广告，避免「付费+广告」诱导观感），并附免责声明与「个人作品/非正式机构」声明。
  - 二维码已配置：`docs/public/image/weixin-me.jpg`（微信加好友，昵称 xianxing）与 `weixin-pay.jpg`（微信支付打赏）；已核验两图均为纯二维码、无荐股/收益等违规文案。缺图时降级为占位提示，不会破图。
- **后续须守住**：加微信后的私域沟通不得演变为荐股/带单/收费咨询；文案不得出现「进群领策略/付费看点位/跟单」等表述。

## 三·补3、SPA 广告切换合规逻辑（2026-12-27）
- **问题**：VitePress 是 SPA，原 `GoogleAdsense.vue` 在模板内重复加载 `adsbygoogle.js` 并用内联 script 只 push 一次，路由切换时组件复用、不重新请求广告 → 广告不切换。
- **合规实现**（`src/components/GoogleAdsense.vue` + `ThemeLayout.vue`）：
  - `adsbygoogle.js` 仅在 `config.js` head 全局加载一次（产物 HTML 仅 1 处），组件内不再重复引入。
  - `ThemeLayout.vue` 用 `<GoogleAdsense :key="route.path">`，路由切换时销毁重建组件、生成全新 `<ins>`。
  - `GoogleAdsense.vue` 在 `onMounted` 中经 `requestAnimationFrame` 等容器布局就绪（宽度 ≥250px，最多 10 帧）后检查 `data-adsbygoogle-status` 并 `push({})` 一次，`onBeforeUnmount` 取消未完成帧，确保每个新广告位仅请求一次。
  - 修「偶发空白」：SPA 切页瞬间容器可能尚未布局，若宽度为 0，AdSense 会因 `availableWidth=0` 静默丢弃该次请求；等宽度就绪再单次 push 可消除此竞态（仅等布局，非定时刷新）。
- **合规红线**：仅随真实页面导航（新 PV）请求广告；**禁止**同一广告位重复 push、定时/自动 refresh 刷展示、或强制 reload 刷广告（均违反 AdSense 广告刷新政策）；`hideAdContent` 页（合规页/支持页）保持不投广告。

## 三·补4、数据工具站内链接规范（2026-12-27）
- 数据工具（AKShare）不使用 `https://xlxm.cn/...` 外链，统一用站内路径 `/document/akshare/document/tutorial.html` + `target="_self"`。
- 原因：AKShare 是拷入 `dist/document/akshare/` 的同夫子站，不在主站 VitePress 路由表中；普通站内链接会被 SPA 路由拦截并 404，`target="_self"` 使其走完整页面加载，既保持同域站内跳转、又避免外链新标签页与外部图标。
- 配置写法：nav 用 `{ link: '/document/akshare/document/tutorial.html', target: '_self' }`；markdown 用 `[文本](/document/akshare/document/tutorial.html){target="_self"}`。

## 三·补5、AKShare 子站站内链接相对化与广告刷新（2026-12-27）
- **问题**：`document/akshare/.vitepress/config.ts` 的 sidebar `base` 原为 `${BASEURL}/document/`（`https://xlxm.cn/document/akshare/document/`），VitePress 将全部侧栏链接判为外链（新标签页 + 外部图标），破坏 SPA 导航，导致 `<GoogleAdsense :key="route.path">` 不随站内跳转重建、广告不刷新。
- **修正**（`document/akshare/.vitepress/config.ts`）：
  - sidebar `base` 改为站内相对 `/document/`（VitePress 再拼 `base:'/document/akshare'` 生成 `/document/akshare/document/*.html`），全部侧栏链接为站内相对路径 → 触发 SPA 导航 → `route.path` 变化 → 广告位销毁重建并单次 `push({})`，随真实 PV 合理刷新。
  - nav「资讯首页」跨应用跳主站，保留 `https://xlxm.cn` 但加 `target: '_self'` + `noIcon: true`，同标签页打开、不显示外链图标（主站为另一套 VitePress 应用，相对 base 无法直接指向根域）。
- **合规红线**：仅随真实页面导航刷新广告；**不**同广告位重复 push、**不**定时/自动 refresh、**不**刷点击/展示；`adsbygoogle.js` 仍全局仅加载一次。markdown 正文中的第三方外链（github、docker 等）为真实外部资源，保持外链不变。
- **实测**：Node 18 本地构建通过，渲染后侧栏/正文站内链接均为 `/document/akshare/...` 相对路径，每页 `adsbygoogle.js` 仅 1 处、SPA 广告切换逻辑完整。

## 三·补6、运营数据 API 授权与 sitemap 提交的合规边界（2026-12-27）
- 仅走 Google 官方 API，不用密码/Cookie/爬虫；AdSense 用 `adsense.readonly`；GSC 因提交 sitemap 需 `webmasters` 读写 scope（写权限严格限定于 sitemap 提交/刷新，不用于改站点设置/删资源/Indexing API 批量推送）。
- 凭证不进公开仓库，仅存本地忽略路径；查询词与收益明细不对外泄露；不刷点击/展示/提交频次。
- 主动提交/刷新 sitemap 前须先对照本清单自查 URL 均为合规页，且 crypto 页 `hideAdContent:true`（第三节待处理项）建议补齐后再提交含加密页的 sitemap。详见 `ctx-0008.md`。

## 四、风险处置原则
- **阻断式**：命中红线 1–5 的内容/功能一律不得上线，先改后发。
- **记录式**：每轮迭代在 `ctx-plan.md` 的「合规检查记录」追加一行：日期、迭代内容、检查结果、风险与处置。
- **可追溯**：所有合规相关改动保留在 git 历史中，便于跨团队/跨 AI 复核。
