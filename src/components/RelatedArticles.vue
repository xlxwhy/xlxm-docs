<template>
  <div v-if="items.length" class="related-articles">
    <h3 class="ra-title">{{ title }}</h3>
    <ul>
      <li v-for="a in items" :key="a.url">
        <a :href="a.url">{{ a.title }}</a>
        <span v-if="a.description" class="ra-desc">{{ a.description }}</span>
      </li>
    </ul>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useData } from 'vitepress'
import { data as allArticles } from '../../docs/.vitepress/data/articles.data.mjs'

// 同板块「相关阅读」：由文章 frontmatter 自动聚合，无需逐篇手写内链
const { page, localeIndex } = useData()
const lang = computed(() => (localeIndex.value === 'en' ? 'en' : 'zh'))

const normalize = (u) => String(u || '').replace(/\.html$/, '').replace(/\/index$/, '/')

const current = computed(() => {
  const rel = String(page.value.relativePath || '')
  const m = rel.match(/^(?:en|zh)\/finance\/([^/]+)\/(?!index\.md)([^/]+)\.md$/)
  return m ? { section: m[1], url: normalize('/' + rel.replace(/\.md$/, '')) } : null
})

const items = computed(() => {
  if (!current.value) return []
  return allArticles
    .filter((a) => a.lang === lang.value && a.section === current.value.section)
    .filter((a) => normalize(a.url) !== current.value.url)
    .slice(0, 5)
})

const title = computed(() => (lang.value === 'en' ? 'Related reading' : '相关阅读'))
</script>

<style scoped>
.related-articles {
  margin-top: 32px;
  padding-top: 16px;
  border-top: 1px solid var(--vp-c-divider);
}

.ra-title {
  font-size: 16px;
  font-weight: 600;
  margin: 0 0 8px;
}

.related-articles ul {
  list-style: none;
  padding: 0;
  margin: 0;
}

.related-articles li {
  padding: 6px 0;
}

.related-articles a {
  font-weight: 500;
  color: var(--vp-c-brand-1);
}

.ra-desc {
  display: block;
  font-size: 13px;
  line-height: 1.6;
  color: var(--vp-c-text-2);
}
</style>
