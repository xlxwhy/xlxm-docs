<template>
  <div class="home-portal">
    <!-- Hero -->
    <section class="hp-hero">
      <p class="hp-eyebrow">{{ t.eyebrow }}</p>
      <h1 class="hp-title">{{ t.title }}</h1>
      <p class="hp-lead">{{ t.lead }}</p>
      <p class="hp-sub">{{ t.sub }}</p>
      <div class="hp-actions">
        <a class="hp-btn hp-btn-primary" :href="t.startLink">{{ t.start }}</a>
        <a class="hp-btn hp-btn-ghost" :href="t.topicsLink">{{ t.topics }}</a>
      </div>
    </section>

    <!-- 资讯专题 -->
    <div class="hp-topics">
      <TopicStream :limit="6" />
    </div>

    <!-- 板块导航 -->
    <section class="hp-section">
      <div class="hp-section-head">
        <h2>{{ t.sectionsTitle }}</h2>
        <a :href="t.allLink">{{ t.allLinkText }} →</a>
      </div>
      <div class="hp-grid">
        <article v-for="sec in sections" :key="sec.key" class="hp-card">
          <div class="hp-card-head">
            <span class="hp-card-mark">{{ sec.no }}</span>
            <h3><a :href="sec.link">{{ sec.name }}</a></h3>
          </div>
          <p class="hp-card-desc">{{ sec.desc }}</p>
          <ul v-if="sec.articles.length" class="hp-card-list">
            <li v-for="a in sec.articles" :key="a.url">
              <a :href="a.url">{{ a.title }}</a>
            </li>
          </ul>
        </article>
      </div>
    </section>

    <!-- 工具与站点信息 -->
    <section class="hp-section">
      <div class="hp-section-head">
        <h2>{{ t.moreTitle }}</h2>
      </div>
      <div class="hp-links">
        <a class="hp-link-card" :href="t.toolsLink" :target="t.toolsTarget">
          <strong>{{ t.toolsTitle }}</strong>
          <span>{{ t.toolsDesc }}</span>
        </a>
        <a class="hp-link-card" :href="t.supportLink">
          <strong>{{ t.supportTitle }}</strong>
          <span>{{ t.supportDesc }}</span>
        </a>
      </div>
    </section>

    <!-- 风险提示 -->
    <aside class="hp-disclaimer">
      <strong>{{ t.riskTitle }}</strong>
      <p>{{ t.riskBody }} <a :href="t.disclaimerLink">{{ t.disclaimerLinkText }}</a>。</p>
    </aside>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useData } from 'vitepress'
import { data as allArticles } from '../../docs/.vitepress/data/articles.data.mjs'

const { localeIndex } = useData()
const lang = computed(() => (localeIndex.value === 'en' ? 'en' : 'zh'))
const prefix = computed(() => (lang.value === 'en' ? '/en' : '/zh'))

const sectionMeta = [
  {
    key: 'stock', no: '01',
    zh: { name: '股票', desc: '基础概念、估值指标（PE/PB）与市场机制' },
    en: { name: 'Stocks', desc: 'Basics, valuation ratios (P/E, P/B) and market rules' }
  },
  {
    key: 'fund', no: '02',
    zh: { name: '基金', desc: '基金分类、指数基金与 ETF、费率与持仓' },
    en: { name: 'Funds', desc: 'Fund types, index funds & ETFs, fees and holdings' }
  },
  {
    key: 'futures', no: '03',
    zh: { name: '期货', desc: '合约机制、保证金与杠杆、套期保值' },
    en: { name: 'Futures', desc: 'Contracts, margin & leverage, hedging' }
  },
  {
    key: 'metal', no: '04',
    zh: { name: '贵金属', desc: '黄金定价逻辑、影响因素与投资工具' },
    en: { name: 'Precious Metals', desc: 'Gold pricing, drivers and instruments' }
  },
  {
    key: 'crypto', no: '05',
    zh: { name: '数字货币', desc: '区块链原理、钱包安全与合规科普（仅技术与合规，不涉及交易）' },
    en: { name: 'Crypto', desc: 'Blockchain basics, wallet safety & compliance (tech and compliance only)' }
  }
]

const sections = computed(() =>
  sectionMeta.map((s) => {
    const meta = s[lang.value]
    return {
      key: s.key,
      no: s.no,
      name: meta.name,
      desc: meta.desc,
      link: `${prefix.value}/finance/${s.key}/`,
      articles: allArticles
        .filter((a) => a.lang === lang.value && a.section === s.key)
        .slice(0, 3)
    }
  })
)

const t = computed(() =>
  lang.value === 'en'
    ? {
        eyebrow: 'Personal project · Non-commercial',
        title: 'Pure Technical Analysis & Financial Education',
        lead: 'Original notes on market-data-based technical analysis and financial concepts across Stocks, Funds, Futures, Precious Metals and Crypto.',
        sub: 'Historical data and method teaching only — no stock picks, no price forecasts, no investment advice.',
        start: 'Start Reading',
        topics: 'Browse Insights',
        startLink: '/en/finance/',
        topicsLink: '/en/finance/topics/',
        sectionsTitle: 'Financial Education',
        allLink: '/en/finance/',
        allLinkText: 'All explainers',
        moreTitle: 'Tools & More',
        toolsTitle: 'Data Tools (AKShare)',
        toolsDesc: 'Open-source financial data API documentation',
        toolsLink: '/document/akshare/document/tutorial.html',
        toolsTarget: '_self',
        supportTitle: 'Support the Author',
        supportDesc: 'Errata, technical exchange and voluntary support',
        supportLink: '/en/site/support',
        riskTitle: 'Risk Notice',
        riskBody: 'This is a personal educational site, not a licensed financial institution. Content is for learning and research only and does not constitute investment advice. See the',
        disclaimerLink: '/en/site/disclaimer',
        disclaimerLinkText: 'Disclaimer'
      }
    : {
        eyebrow: '个人作品 · 非商业站点',
        title: '行情数据纯技术分析与金融知识科普',
        lead: '聚焦股票、基金、期货、贵金属、数字货币五大领域，分享基于历史行情数据的原创技术分析方法与金融基础科普。',
        sub: '仅作历史数据描述、指标原理与方法教学，不荐股、不预测涨跌、不构成投资建议。',
        start: '开始阅读',
        topics: '浏览资讯专题',
        startLink: '/zh/finance/',
        topicsLink: '/zh/finance/topics/',
        sectionsTitle: '金融科普',
        allLink: '/zh/finance/',
        allLinkText: '全部科普',
        moreTitle: '工具与更多',
        toolsTitle: '数据来源与计算口径',
        toolsDesc: '六类数据源、区间约定与复算方法',
        toolsLink: '/zh/finance/data-notes',
        toolsTarget: null,
        supportTitle: '支持作者',
        supportDesc: '内容勘误、技术交流与自愿支持',
        supportLink: '/zh/site/support',
        riskTitle: '风险提示',
        riskBody: '本站为个人作品，非正式金融机构，内容仅供学习与研究参考，不构成任何投资建议。详见',
        disclaimerLink: '/zh/site/disclaimer',
        disclaimerLinkText: '免责声明'
      }
)
</script>

<style scoped>
.home-portal {
  max-width: 960px;
  margin: 0 auto;
}

/* Hero */
.hp-hero {
  padding: 40px 0 36px;
  border-bottom: 1px solid var(--vp-c-divider);
}
.hp-eyebrow {
  margin: 0 0 12px;
  font-size: 0.85rem;
  letter-spacing: 0.08em;
  color: var(--vp-c-brand-1);
  font-weight: 600;
}
.hp-title {
  margin: 0 0 16px;
  font-size: 2.1rem;
  line-height: 1.3;
  letter-spacing: -0.01em;
  font-weight: 700;
}
.hp-lead {
  margin: 0 0 10px;
  font-size: 1.05rem;
  line-height: 1.7;
  color: var(--vp-c-text-1);
  max-width: 720px;
}
.hp-sub {
  margin: 0 0 24px;
  font-size: 0.9rem;
  line-height: 1.6;
  color: var(--vp-c-text-2);
}
.hp-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
}
.hp-btn {
  display: inline-flex;
  align-items: center;
  padding: 9px 20px;
  border-radius: 6px;
  font-size: 0.95rem;
  font-weight: 600;
  text-decoration: none;
  transition: background-color 0.15s, border-color 0.15s, color 0.15s;
}
.hp-btn-primary {
  background: var(--vp-c-brand-1);
  color: #fff;
}
/* 悬停改为加深底色，不用整体降透明度（降透明度会把白字一起冲淡） */
.hp-btn-primary:hover {
  background: var(--vp-c-brand-2);
  color: #fff;
}
.hp-btn-ghost {
  border: 1px solid var(--vp-c-divider);
  color: var(--vp-c-text-1);
}
.hp-btn-ghost:hover {
  border-color: var(--vp-c-brand-1);
  color: var(--vp-c-brand-1);
  background: var(--vp-c-brand-soft);
}

/* Section common */
.hp-section {
  margin: 40px 0;
}
.hp-section-head {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 12px;
  border-bottom: 1px solid var(--vp-c-divider);
  padding-bottom: 10px;
  margin-bottom: 20px;
}
.hp-section-head h2 {
  margin: 0;
  font-size: 1.4rem;
  line-height: 1.4;
}
.hp-section-head a {
  font-size: 0.9rem;
  color: var(--vp-c-brand-1);
  text-decoration: none;
  white-space: nowrap;
}
.hp-section-head a:hover {
  text-decoration: underline;
}

/* Section cards */
.hp-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(270px, 1fr));
  gap: 16px;
}
.hp-card {
  border: 1px solid var(--vp-c-divider);
  border-radius: 8px;
  padding: 18px 20px;
  background: var(--vp-c-bg-soft);
  transition: border-color 0.15s;
}
.hp-card:hover {
  border-color: var(--vp-c-brand-1);
}
.hp-card-head {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 8px;
}
.hp-card-mark {
  font-size: 0.75rem;
  font-weight: 700;
  color: var(--vp-c-brand-1);
  background: var(--vp-c-brand-soft);
  padding: 2px 7px;
  border-radius: 4px;
}
.hp-card-head h3 {
  margin: 0;
  font-size: 1.1rem;
  line-height: 1.4;
}
.hp-card-head h3 a {
  color: var(--vp-c-text-1);
  text-decoration: none;
}
.hp-card-head h3 a:hover {
  color: var(--vp-c-brand-1);
}
.hp-card-desc {
  margin: 0 0 12px;
  font-size: 0.88rem;
  line-height: 1.6;
  color: var(--vp-c-text-2);
}
.hp-card-list {
  list-style: none;
  margin: 0;
  padding: 10px 0 0;
  border-top: 1px solid var(--vp-c-divider);
}
.hp-card-list li {
  font-size: 0.85rem;
  line-height: 1.7;
}
.hp-card-list a {
  color: var(--vp-c-text-1);
  text-decoration: none;
}
.hp-card-list a:hover {
  color: var(--vp-c-brand-1);
}

/* Topic stream */
.hp-topics :deep(.topic-stream) {
  margin: 40px 0;
}

/* More links */
.hp-links {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 16px;
}
.hp-link-card {
  display: flex;
  flex-direction: column;
  gap: 6px;
  border: 1px solid var(--vp-c-divider);
  border-radius: 8px;
  padding: 16px 20px;
  text-decoration: none;
  transition: border-color 0.15s;
}
.hp-link-card:hover {
  border-color: var(--vp-c-brand-1);
}
.hp-link-card strong {
  font-size: 1rem;
  color: var(--vp-c-text-1);
}
.hp-link-card span {
  font-size: 0.86rem;
  color: var(--vp-c-text-2);
}

/* Disclaimer */
.hp-disclaimer {
  margin: 40px 0 8px;
  padding: 16px 20px;
  border-left: 3px solid var(--vp-c-brand-1);
  background: var(--vp-c-bg-soft);
  border-radius: 0 6px 6px 0;
  font-size: 0.88rem;
  line-height: 1.7;
  color: var(--vp-c-text-2);
}
.hp-disclaimer strong {
  color: var(--vp-c-text-1);
}
.hp-disclaimer p {
  margin: 6px 0 0;
}
</style>
