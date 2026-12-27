
module.exports = {
  outline: {
    label: "On this page"
  },
  lastUpdatedText: "Last Updated",
  nav: [
    {
      text: 'Financial Education',
      items: [
        { text: 'Overview', link: '/en/finance/' },
        { text: 'Stocks', link: '/en/finance/stock/' },
        { text: 'Funds', link: '/en/finance/fund/' },
        { text: 'Futures', link: '/en/finance/futures/' },
        { text: 'Metals', link: '/en/finance/metal/' },
        { text: 'Crypto', link: '/en/finance/crypto/' },
      ]
    },
    { text: 'Insights', link: '/en/finance/topics/' },
    // Internal sub-site, not an external link; target=_self avoids SPA 404
    { text: 'Data Tools', link: '/document/akshare/document/tutorial.html', target: '_self' },
    { text: 'Support', link: '/en/site/support' },
    { text: 'About', link: '/en/site/about' },
  ],

  sidebar: {
    "/en/finance/stock/": [
      { text: 'Stocks', items: [
        { text: 'Overview', link: '/en/finance/stock/' },
        { text: 'What Is a Stock', link: '/en/finance/stock/what-is-stock' },
        { text: 'P/E and P/B', link: '/en/finance/stock/pe-pb' },
      ]}
    ],
    "/en/finance/fund/": [
      { text: 'Funds', items: [
        { text: 'Overview', link: '/en/finance/fund/' },
        { text: 'Fund Types & Terms', link: '/en/finance/fund/fund-basics' },
        { text: 'Index Funds & ETFs', link: '/en/finance/fund/index-etf' },
      ]}
    ],
    "/en/finance/futures/": [
      { text: 'Futures', items: [
        { text: 'Overview', link: '/en/finance/futures/' },
        { text: 'Contracts & Margin', link: '/en/finance/futures/futures-basics' },
      ]}
    ],
    "/en/finance/metal/": [
      { text: 'Precious Metals', items: [
        { text: 'Overview', link: '/en/finance/metal/' },
        { text: 'Gold Pricing', link: '/en/finance/metal/gold-basics' },
      ]}
    ],
    "/en/finance/crypto/": [
      { text: 'Crypto', items: [
        { text: 'Overview', link: '/en/finance/crypto/' },
        { text: 'Blockchain & Wallet Safety', link: '/en/finance/crypto/crypto-basics' },
      ]}
    ],
    "/en/site/": [
      { text: 'Site', items: [
        { text: 'About', link: '/en/site/about' },
        { text: 'Support the Author', link: '/en/site/support' },
        { text: 'Disclaimer', link: '/en/site/disclaimer' },
        { text: 'Privacy Policy', link: '/en/site/privacy' },
        { text: 'Contact', link: '/en/site/contact' },
      ]}
    ]
  },
  footer: {
    message: '<a href="/en/site/about.html">About</a> | <a href="/en/site/support.html">Support</a> | <a href="/en/site/contact.html">Contact</a> | <a href="/en/site/disclaimer.html">Disclaimer</a> | <a href="/en/site/privacy.html">Privacy</a> ',
    copyright: 'Copyright © 2018-present xlxm.cn — Personal project, not a licensed financial institution.'
  },
  docFooter: { prev: "Previous", next: "Next" }
}
