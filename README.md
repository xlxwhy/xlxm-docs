# 金融茶馆 · xlxm.cn

金融知识科普站点：用公开行情数据讲清「一个数字怎么算出来、口径差在哪」，并逐条标注数据来源与计算过程。

- 站点：<https://xlxm.cn/>
- 定位：个人作品，非金融机构、不提供持牌服务；内容为金融知识科普与基于历史行情数据的纯技术分析方法讲解
- **不荐股、不预测涨跌、不承诺收益、不给买卖点位**，全站内容不构成投资建议

## 内容板块

| 板块 | 入口 | 内容方向 |
|------|------|----------|
| 股票 | [/zh/finance/stock/](https://xlxm.cn/zh/finance/stock/) | 交易规则、估值指标口径、K 线与波动率的算法 |
| 基金 | [/zh/finance/fund/](https://xlxm.cn/zh/finance/fund/) | 分类维度、三种净值口径、费率与费后收益、折溢价与跟踪误差 |
| 期货 | [/zh/finance/futures/](https://xlxm.cn/zh/finance/futures/) | 合约机制、保证金与强平线、结算价与风险度 |
| 贵金属 | [/zh/finance/metal/](https://xlxm.cn/zh/finance/metal/) | 盎司换算、四层价差、定价与参与工具 |
| 数字货币 | [/zh/finance/crypto/](https://xlxm.cn/zh/finance/crypto/) | 链结构与钱包安全、属地监管框架（纯科普，无交易引导） |
| 数据口径 | [/zh/finance/data-notes.html](https://xlxm.cn/zh/finance/data-notes.html) | 每篇文章用了哪些接口、哪个区间、哪种复权与年化因子 |

## 技术栈与本地构建

VitePress 1.6.3 + Node 18，GitHub Actions 部署到 GitHub Pages。

```bash
npm run i                     # 安装依赖（npmmirror 源）
npm run dev                   # 本地预览 docs
npm run build                 # 构建主站到 docs/.vitepress/dist
npm run build:document:akshare  # 构建 AKShare 文档子站（第三方文档镜像，全站 noindex）
```

新增文章需要手工加入 `docs/.vitepress/configs/config-zh.js` 的 sidebar。

## 写作与合规

- 写作门槛与 AI 痕迹自查见 `context/ctx-writing.md`
- 合规红线（不荐股、不预测、不采集洗稿等）见 `context/ctx-compliance.md`
- 站点路线、阶段目标与运营节奏见 `context/ctx-plan.md`、`context/ctx-0011.md`

## 声明

本站所有内容仅供参考与学习，不构成任何投资建议、要约或承诺。市场有风险，决策需独立判断。详见[免责声明](https://xlxm.cn/zh/site/disclaimer.html)。
