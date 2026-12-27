
const configEn=require("./configs/config-en.js")
const configZh=require("./configs/config-zh.js")
 
 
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
      title: '金融小馆',
      description: '个人金融技术分析与知识科普：基于行情数据的纯趋势技术分析，覆盖股票、基金、期货、贵金属、数字货币。非投资建议。',
      themeConfig: configZh
    },
    en: {
      label: 'English',
      lang: 'en-US',
      title: 'Jinrong Xiaoguan',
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
  sitemap: {
    hostname: 'https://xlxm.cn',
    // 仅提交金融博客（中/英）与站点合规页，排除历史采集资讯与非金融内容
    // 注意：item.url 无前导斜杠，如 zh/finance/stock/
    transformItems(items) {
      return items.filter(item =>
        item.url.startsWith('zh/finance/') ||
        item.url.startsWith('zh/site/') ||
        (item.url.startsWith('en/') && !item.url.startsWith('en/news/'))
      )
    }
  }
}


