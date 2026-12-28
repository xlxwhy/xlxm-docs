---
layout: doc
title: 金融科普
sidebar: false
footer: true
prev: false
next: false
hideAdContent: false
description: 金融茶馆金融科普总览：按股票、基金、期货、贵金属、数字货币五个板块整理的原创科普与方法类文章索引，附全部文章清单与阅读路径，不构成投资建议。
keywords: 金融科普, 股票入门, 基金知识, 期货保证金, 黄金定价, 技术分析, 金融茶馆
date: 2026-12-29
---

# 金融科普

金融茶馆是个人的写作站点，不是金融机构，也不提供任何持牌服务。这里的内容只有两类：**把金融概念讲清楚**，和**把可复算的计算过程写出来**。本站不荐股、不预测涨跌、不给买卖点位，也不做行情点评；所有示例数据都标明来源与取数日，读者可以自己复算一遍。

## 本站文章的三条主线

写文章前我会先问一句「这篇解决什么问题」，所以文章大致落在三条线上：

| 主线 | 解决的问题 | 典型文章 | 读完之后你能做什么 |
|------|-----------|----------|--------------------|
| 概念 | 这个词到底指什么，边界在哪 | [什么是股票](/zh/finance/stock/what-is-stock)、[基金分类与术语](/zh/finance/fund/fund-basics)、[期货合约与保证金](/zh/finance/futures/futures-basics) | 看懂产品说明书与合同条款里的术语 |
| 方法 | 这个数怎么算出来，口径怎么选 | [移动平均线 MA 与滞后性](/zh/finance/stock/ma-lag)、[波动率怎么算](/zh/finance/stock/volatility-std)、[跟踪误差怎么算](/zh/finance/fund/tracking-error) | 用公开数据自己复算出同一个数 |
| 数据 | 历史上它实际表现成什么样 | [ETF 折溢价](/zh/finance/fund/premium-discount)、[费率与费后收益](/zh/finance/fund/fee-after-cost)、[美古冲突事件对市场的影响有多大](/zh/finance/topics/us-cuba-conflict-market-impact) | 判断一个说法有没有数据支撑 |

第三条线上我刻意保守：只做**历史数据的客观描述与统计**，不把历史规律外推成未来判断。凡是涉及「接下来会怎样」的问题，本文一律不回答。

## 全部文章索引

### 股票

- [什么是股票](/zh/finance/stock/what-is-stock)：股东权利、一级市场与二级市场、波动是常态还是例外（附上证指数 1022 个交易日分布）
- [市盈率 PE 与市净率 PB](/zh/finance/stock/pe-pb)：两个指标的分母是什么、什么时候失效、如何用恒等式判断「涨的是价格还是盈利」
- [K 线四价与成交量](/zh/finance/stock/kline-volume)：开高低收怎么读，成交量与价格的关系，为什么单根 K 线不含方向信息
- [移动平均线 MA 与滞后性](/zh/finance/stock/ma-lag)：MA 的递推计算、为什么均线天然滞后、金叉死叉为什么不能当信号
- [波动率怎么算](/zh/finance/stock/volatility-std)：日收益率标准差、样本与总体口径、年化的 √252 从哪来

### 基金

- [基金分类与术语](/zh/finance/fund/fund-basics)：按标的、运作方式、份额类别三个维度分类，讲清净值 / 累计净值 / 每万份收益三个口径
- [指数基金与 ETF](/zh/finance/fund/index-etf)：指数怎么编制、ETF 怎么复制、用 β 与跟踪误差衡量复制质量
- [费率与费后收益](/zh/finance/fund/fee-after-cost)：管理费、托管费、申赎费怎么从收益里扣，A/C 份额的临界持有期怎么算
- [跟踪误差怎么算](/zh/finance/fund/tracking-error)：跟踪误差与跟踪偏离度的区别、日频年化的算法与局限
- [ETF 折溢价](/zh/finance/fund/premium-discount)：折溢价的计算口径、IOPV 与正式净值的差异、申赎套利为何不总能抹平价差

### 期货

- [期货合约与保证金](/zh/finance/futures/futures-basics)：合约乘数、保证金与杠杆的算术关系、强平线怎么算出来（附螺纹钢真实价格示例）

### 贵金属

- [黄金定价与影响因素](/zh/finance/metal/gold-basics)：实际利率、美元、避险与央行购金四个锚，以及「黄金是低波动资产」这个误解

### 数字货币（仅技术与合规科普）

- [区块链与钱包安全科普](/zh/finance/crypto/crypto-basics)：私钥、公钥、地址的生成链，哈希的三条性质，以及最常见的钱包骗局形态

### 资讯专题

- [后量子密码与区块链钱包签名安全](/zh/finance/topics/post-quantum-wallet-signatures)：Shor 算法威胁的边界、后量子签名三条路线、链上迁移的工程难点
- [美古冲突事件对市场的影响有多大](/zh/finance/topics/us-cuba-conflict-market-impact)：用七次事件窗口检验「地缘冲突必然冲击市场」这一直觉

## 数据从哪来，怎么复算

本站所有行情数字都来自可公开核验的接口，计算过程写在各篇文末的「参考与计算口径」里。统一的数据源、区间、复权约定与已知误差，集中记录在[数据来源与计算口径](/zh/finance/data-notes)：如果某篇文章的数字你复算不出来，先看这一页的口径说明，再看是否是我写错了。

## 怎么读比较省时间

- 完全新手：从[什么是股票](/zh/finance/stock/what-is-stock)和[基金分类与术语](/zh/finance/fund/fund-basics)开始，先建立「我买的是什么」这个概念，再碰指标。
- 会看盘但不会算：直接跳到[波动率怎么算](/zh/finance/stock/volatility-std)与[跟踪误差怎么算](/zh/finance/fund/tracking-error)，两篇都给了可复算的中间值。
- 只想判断某个说法靠不靠谱：看[ETF 折溢价](/zh/finance/fund/premium-discount)与[美古冲突事件对市场的影响有多大](/zh/finance/topics/us-cuba-conflict-market-impact)，这两篇的重点都是「一个流行说法在数据上站不站得住」。

## 关于内容与勘误

文章由本人独立撰写，数据自己算、图自己画，不转载、不洗稿、不做 AI 批量灌水。发现算错、口径错或表述有歧义，欢迎通过[联系方式](/zh/site/contact)指出，我会在文末修订说明里记一行——**改数字必须留痕**，这是本站的规矩。

> **风险提示**：本站所有内容仅供学习与研究参考，不构成任何投资建议，不推荐具体标的，不预测涨跌。市场有风险，决策需独立判断并自行承担后果，详见[免责声明](/zh/site/disclaimer)。
