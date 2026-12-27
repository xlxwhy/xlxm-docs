<template>
  <ul v-if="items.length" class="section-articles">
    <li v-for="a in items" :key="a.url">
      <a :href="a.url">{{ a.title }}</a>
      <span v-if="a.description" class="sa-desc">{{ a.description }}</span>
    </li>
  </ul>
</template>

<script setup>
import { computed } from 'vue'
import { useData } from 'vitepress'
import { data as allArticles } from '../../docs/.vitepress/data/articles.data.mjs'

// 板块文章列表自动生成：新增文章无需回改板块页
const props = defineProps({
  section: { type: String, required: true }
})

const { localeIndex } = useData()
const lang = computed(() => (localeIndex.value === 'en' ? 'en' : 'zh'))
const items = computed(() =>
  allArticles.filter((a) => a.lang === lang.value && a.section === props.section)
)
</script>

<style scoped>
.section-articles {
  list-style: none;
  padding: 0;
  margin: 0 0 16px;
}

.section-articles li {
  padding: 8px 0;
  border-bottom: 1px solid var(--vp-c-divider);
}

.section-articles a {
  font-weight: 500;
  color: var(--vp-c-brand-1);
}

.sa-desc {
  display: block;
  font-size: 13px;
  line-height: 1.6;
  color: var(--vp-c-text-2);
}
</style>
