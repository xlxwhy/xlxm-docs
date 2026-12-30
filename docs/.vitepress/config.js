
const configEn=require("./configs/config-en.js")
const configZh=require("./configs/config-zh.js")

const SITE_URL = 'https://xlxm.cn'
const SITE_NAME_ZH = '金融茶馆'
const SITE_NAME_EN = 'Financial Teahouse'

// 构建产物路径：index.md → 目录式 URL，其余 → .html（本站 cleanUrls 未开启）
function toPath(relativePath) {
  let p = '/' + String(relativePath || 'index.md').replace(/\.md$/, '')
  if (p.endsWith('/index')) p = p.slice(0, -'index'.length)
  else p += '.html'
  return p
}

// 统一注入 canonical / hreflang / og / JSON-LD，避免逐页手写
function buildSeoHead({ pageData }) {
  const rel = pageData.relativePath || 'index.md'
  const path = toPath(rel)
  const isEn = rel.startsWith('en/')
  const fm = pageData.frontmatter || {}
  const desc = pageData.description || fm.description || ''
  const title = fm.title || pageData.title || (isEn ? SITE_NAME_EN : SITE_NAME_ZH)

  // /zh/ 与 / 内容完全相同，统一指向根路径，避免重复首页
  const canonical = SITE_URL + (path === '/zh/' ? '/' : path)
  const isHome = path === '/' || path === '/zh/' || path === '/en/'
  const zhHref = isHome ? SITE_URL + '/' : (isEn ? SITE_URL + '/zh' + path.slice(3) : SITE_URL + path)

  const isArticle = !!fm.date && /^\/(zh|en)\/finance\//.test(path)
  const modified = pageData.lastUpdated ? new Date(pageData.lastUpdated).toISOString() : undefined

  const head = [['link', { rel: 'canonical', href: canonical }]]
  // 英文站整体 noindex：内容为中文页直译，篇幅与本地化均不达标，暂不参与索引（见 ctx-plan D2）
  if (isEn) head.push(['meta', { name: 'robots', content: 'noindex,follow' }])
  // hreflang 仅在中文页输出；en 已 noindex，指向它的替代链接属于无效信号
  if (!isEn) {
    head.push(['link', { rel: 'alternate', hreflang: 'zh-CN', href: zhHref }])
    head.push(['link', { rel: 'alternate', hreflang: 'x-default', href: zhHref }])
  }
  head.push(
    ['meta', { property: 'og:type', content: isArticle ? 'article' : 'website' }],
    ['meta', { property: 'og:site_name', content: isEn ? SITE_NAME_EN : SITE_NAME_ZH }],
    ['meta', { property: 'og:title', content: title }],
    ['meta', { property: 'og:description', content: desc }],
    ['meta', { property: 'og:url', content: canonical }],
    ['meta', { property: 'og:locale', content: isEn ? 'en_US' : 'zh_CN' }],
    ['meta', { name: 'twitter:card', content: 'summary' }],
    ['meta', { name: 'twitter:title', content: title }],
    ['meta', { name: 'twitter:description', content: desc }],
  )

  if (isArticle) {
    head.push(['meta', { property: 'article:published_time', content: String(fm.date) }])
    if (modified) head.push(['meta', { property: 'article:modified_time', content: modified }])
  }

  const jsonLd = {
    '@context': 'https://schema.org',
    '@type': isArticle ? 'Article' : 'WebSite',
    name: isArticle ? undefined : (isEn ? SITE_NAME_EN : SITE_NAME_ZH),
    headline: isArticle ? title : undefined,
    description: desc,
    url: canonical,
    inLanguage: isEn ? 'en-US' : 'zh-CN',
  }
  if (isArticle) {
    jsonLd.datePublished = String(fm.date)
    if (modified) jsonLd.dateModified = modified
    jsonLd.mainEntityOfPage = { '@type': 'WebPage', '@id': canonical }
    jsonLd.author = { '@type': 'Organization', name: SITE_NAME_ZH, url: SITE_URL }
    jsonLd.publisher = { '@type': 'Organization', name: SITE_NAME_ZH, url: SITE_URL }
    jsonLd.isAccessibleForFree = true
  }
  Object.keys(jsonLd).forEach((k) => { if (jsonLd[k] === undefined) delete jsonLd[k] })
  head.push(['script', { type: 'application/ld+json' }, JSON.stringify(jsonLd)])

  return head
}
 
 
module.exports = {
  lang: "zh",
  base:"/",
  lastUpdated: true,
  appearance: "light", 
  ignoreDeadLinks: true,
  locales: {
    root: {
      label: '简体中文',
      lang: 'zh-CN',
      title: '金融茶馆',
      description: '个人金融技术分析与知识科普：基于行情数据的纯趋势技术分析，覆盖股票、基金、期货、贵金属、数字货币。非投资建议。',
      themeConfig: configZh
    },
    en: {
      label: 'English',
      lang: 'en-US',
      title: 'Financial Teahouse',
      description: 'Personal notes on pure technical analysis of market data and financial education. Not investment advice.',
      themeConfig: configEn
    }
  },
  
  // vitepress对自动广告的适应比较差
  head: [
    // 浏览器语言自动识别：首次访问且无手动偏好时，英文浏览器跳 /en/
    [
      'script',
      {},
      `(function(){try{var k='jr_xg_lang';if(localStorage.getItem(k))return;
        var l=(navigator.language||'').toLowerCase();if(l.indexOf('en')!==0)return;
        var p=location.pathname;if(p!=='/'&&p!=='/index.html')return;
        localStorage.setItem(k,'en');location.replace('/en/');
      }catch(e){}})();`
    ],
    // <!-- Clarity tracking code for https://xlxf.cn/ -->
    // [
    //   'script',
    //   {},
    //   `
    //   (function(c,l,a,r,i,t,y){
    //       c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};
    //       t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i+"?ref=bwt";
    //       y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);
    //     })(window, document, "clarity", "script", "k0ogsddggc");
    //   `
    // ],
    // <!-- Google tag (gtag.js) -->
    // [
    //   "script",
    //   { 
    //     async: "true", 
    //     src: "https://www.googletagmanager.com/gtag/js?id=G-BX7E3SHYKW"
    //   }
    // ],
    // [
    //   'script', {},
    //   `
    //   window.dataLayer = window.dataLayer || [];
    //   function gtag(){dataLayer.push(arguments);}
    //   gtag('js', new Date());
    //   gtag('config', 'G-BX7E3SHYKW');
    //   `
    // ],
    // Adsense
    [
      "script",
      {
        "client": "ca-pub-6579111049316949",
        async: true,
        crossorigin: "anonymous",
        src: "https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-6579111049316949"
      }
    ]
    ,
    // Adsense 广告拦截收入挽回，无法访问google.com
    // [
    //   "script",
    //   { 
    //     nonce: "8_Y3EEAzCOpbhbeJJhVnDQ",
    //     async: true,
    //     crossorigin: "anonymous",
    //     src: "https://fundingchoicesmessages.google.com/i/pub-6579111049316949?ers=1"
    //   }
    // ],
    // [
    //   'script', {nonce: "8_Y3EEAzCOpbhbeJJhVnDQ"},
    //   `
    //   (function() {function signalGooglefcPresent() {if (!window.frames['googlefcPresent']) {if (document.body) {const iframe = document.createElement('iframe'); iframe.style = 'width: 0; height: 0; border: none; z-index: -1000; left: -1000px; top: -1000px;'; iframe.style.display = 'none'; iframe.name = 'googlefcPresent'; document.body.appendChild(iframe);} else {setTimeout(signalGooglefcPresent, 0);}}}signalGooglefcPresent();})();
    //   `
    // ],
 
    // [
    //   "script",
    //   {  
    //     async: true, 
    //     src: "https://docs.opencv.org/master/opencv.js"
    //   }
    // ],
 
 
  ],

  markdown: {
      lineNumbers: true
  },
  themeConfig: {
    logo: '/favicon.svg',
    aside: false,
    // 根 locale 的页面文件放在 zh/ 目录下，VitePress 仍按"根 locale 无前缀"推导对应语言链接，
    // 会生成 /en/zh/... 死链；关闭 i18nRouting 后语言切换只跳各语言首页（均存在）
    i18nRouting: false,
    outline: {
      level: "deep", 
    },    


    locales: {
      "/": configZh,
      "/en/": configEn
    },

    // socialLinks: [
    //   { icon: 'github', link: 'https://github.com/whimpark/xlxf.github.io' }
    // ],
    search: {
      provider: 'local'
    }
  },
  transformHead: buildSeoHead,
  sitemap: {
    hostname: SITE_URL,
    // /zh/ 与 / 内容重复，仅保留根路径；en 站整体 noindex，不再进入 sitemap
    // 同时清掉条目上的 alternateLinks（VitePress 会自动写入指向 /en/ 的 hreflang）
    transformItems(items) {
      const kept = items.filter((i) => {
        const u = String(i.url)
        return !/^\/?zh(\/index\.html)?\/?$/.test(u) && !/^\/?en(\/|$)/.test(u)
      })
      // 首页条目（/）拿不到 md 页面的 lastmod，用全站最新 lastmod 补齐，避免首页缺失新鲜度信号
      const newest = kept.reduce((m, i) => (i.lastmod && i.lastmod > m ? i.lastmod : m), '')
      return kept.map((i) => {
        delete i.links
        if (!i.lastmod && newest) i.lastmod = newest
        return i
      })
    }
  }
}


