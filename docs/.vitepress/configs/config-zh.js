
module.exports = {
  outline: {
    label: "目录大纲"
  },
  lastUpdatedText: "最近更新",

  nav: [
    {
      text: '金融科普',
      items: [
        { text: '全部科普', link: '/zh/finance/' },
        { text: '股票', link: '/zh/finance/stock/' },
        { text: '基金', link: '/zh/finance/fund/' },
        { text: '期货', link: '/zh/finance/futures/' },
        { text: '贵金属', link: '/zh/finance/metal/' },
        { text: '数字货币', link: '/zh/finance/crypto/' },
        { text: '数据口径', link: '/zh/finance/data-notes' },
      ]
    },
    { text: '资讯专题', link: '/zh/finance/topics/' },
    { text: '支持作者', link: '/zh/site/support' },
    { text: '关于', link: '/zh/site/about' },
  ],

  sidebar: {
    // 兜底侧栏：全部科普页、口径页与专题页共用；更具体的 "/zh/finance/xxx/" 分组优先
    "/zh/finance/": [
      { text: '全部科普', items: [
        { text: '科普总览', link: '/zh/finance/' },
        { text: '数据来源与计算口径', link: '/zh/finance/data-notes' },
      ]},
      { text: '股票', items: [
        { text: '板块概览', link: '/zh/finance/stock/' },
        { text: '什么是股票', link: '/zh/finance/stock/what-is-stock' },
        { text: '市盈率 PE 与市净率 PB', link: '/zh/finance/stock/pe-pb' },
        { text: 'K 线四价与成交量', link: '/zh/finance/stock/kline-volume' },
        { text: '移动平均线 MA 与滞后性', link: '/zh/finance/stock/ma-lag' },
        { text: '波动率怎么算', link: '/zh/finance/stock/volatility-std' },
      ]},
      { text: '基金', items: [
        { text: '板块概览', link: '/zh/finance/fund/' },
        { text: '基金分类与术语', link: '/zh/finance/fund/fund-basics' },
        { text: '指数基金与 ETF', link: '/zh/finance/fund/index-etf' },
        { text: '费率与费后收益', link: '/zh/finance/fund/fee-after-cost' },
        { text: '跟踪误差怎么算', link: '/zh/finance/fund/tracking-error' },
        { text: 'ETF 折溢价', link: '/zh/finance/fund/premium-discount' },
      ]},
      { text: '期货', items: [
        { text: '板块概览', link: '/zh/finance/futures/' },
        { text: '期货合约与保证金', link: '/zh/finance/futures/futures-basics' },
      ]},
      { text: '贵金属', items: [
        { text: '板块概览', link: '/zh/finance/metal/' },
        { text: '黄金定价与影响因素', link: '/zh/finance/metal/gold-basics' },
      ]},
      { text: '数字货币', items: [
        { text: '板块概览', link: '/zh/finance/crypto/' },
        { text: '区块链与钱包安全科普', link: '/zh/finance/crypto/crypto-basics' },
      ]},
      { text: '资讯专题', items: [
        { text: '专题首页', link: '/zh/finance/topics/' },
        { text: '后量子密码与钱包签名安全', link: '/zh/finance/topics/post-quantum-wallet-signatures' },
        { text: '美古冲突事件对市场的影响有多大', link: '/zh/finance/topics/us-cuba-conflict-market-impact' },
      ]},
    ],
    "/zh/finance/stock/": [
      { text: '股票', items: [
        { text: '板块概览', link: '/zh/finance/stock/' },
        { text: '什么是股票', link: '/zh/finance/stock/what-is-stock' },
        { text: '市盈率 PE 与市净率 PB', link: '/zh/finance/stock/pe-pb' },
        { text: 'K 线四价与成交量', link: '/zh/finance/stock/kline-volume' },
        { text: '移动平均线 MA 与滞后性', link: '/zh/finance/stock/ma-lag' },
        { text: '波动率怎么算', link: '/zh/finance/stock/volatility-std' },
      ]}
    ],
    "/zh/finance/fund/": [
      { text: '基金', items: [
        { text: '板块概览', link: '/zh/finance/fund/' },
        { text: '基金分类与术语', link: '/zh/finance/fund/fund-basics' },
        { text: '指数基金与 ETF', link: '/zh/finance/fund/index-etf' },
        { text: '费率与费后收益', link: '/zh/finance/fund/fee-after-cost' },
        { text: '跟踪误差怎么算', link: '/zh/finance/fund/tracking-error' },
        { text: 'ETF 折溢价', link: '/zh/finance/fund/premium-discount' },
      ]}
    ],
    "/zh/finance/futures/": [
      { text: '期货', items: [
        { text: '板块概览', link: '/zh/finance/futures/' },
        { text: '期货合约与保证金', link: '/zh/finance/futures/futures-basics' },
      ]}
    ],
    "/zh/finance/metal/": [
      { text: '贵金属', items: [
        { text: '板块概览', link: '/zh/finance/metal/' },
        { text: '黄金定价与影响因素', link: '/zh/finance/metal/gold-basics' },
      ]}
    ],
    "/zh/finance/crypto/": [
      { text: '数字货币', items: [
        { text: '板块概览', link: '/zh/finance/crypto/' },
        { text: '区块链与钱包安全科普', link: '/zh/finance/crypto/crypto-basics' },
      ]}
    ],
    "/zh/site/": [
      { text: '站点信息', items: [
        { text: '关于我们', link: '/zh/site/about' },
        { text: '支持作者', link: '/zh/site/support' },
        { text: '免责声明', link: '/zh/site/disclaimer' },
        { text: '隐私条款', link: '/zh/site/privacy' },
        { text: '联系我们', link: '/zh/site/contact' },
      ]}
    ]
  },
  footer: {
    message: '<a href="/zh/site/about.html">关于我们</a> | <a href="/zh/site/support.html">支持作者</a> | <a href="/zh/site/contact.html">联系我们</a> | <a href="/zh/site/disclaimer.html">免责声明</a> | <a href="/zh/site/privacy.html">隐私条款</a> ',
    copyright: 'Copyright © 2018-present xlxm.cn ICP备案 '
  },
  docFooter: { prev: "上一篇", next: "下一篇" }
}
