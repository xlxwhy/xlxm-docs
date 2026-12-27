<template>
  <div class="topic-stream">
    <div class="topic-stream-head">
      <h2 class="topic-stream-title">{{ label.title }}</h2>
      <a class="topic-stream-more" :href="listUrl">{{ label.more }} →</a>
    </div>

    <p v-if="!items.length" class="topic-stream-empty">{{ label.empty }}</p>

    <ul v-else class="topic-stream-list">
      <li v-for="item in items" :key="item.url" class="topic-stream-item">
        <a :href="item.url" class="topic-stream-link">
          <div class="topic-stream-meta">
            <span v-if="item.category" class="topic-stream-tag">{{ item.category }}</span>
            <time v-if="item.date" :datetime="item.date">{{ item.date }}</time>
          </div>
          <h3 class="topic-stream-name">{{ item.title }}</h3>
          <p v-if="item.description" class="topic-stream-desc">{{ item.description }}</p>
        </a>
      </li>
    </ul>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useData } from 'vitepress'
import { data as allTopics } from '../../docs/.vitepress/data/topics.data.mjs'

const props = defineProps({
  limit: { type: Number, default: 10 }
})

const { localeIndex } = useData()
const lang = computed(() => (localeIndex.value === 'en' ? 'en' : 'zh'))
const listUrl = computed(() => (lang.value === 'en' ? '/en/finance/topics/' : '/zh/finance/topics/'))

const items = computed(() => {
  const list = allTopics.filter((t) => t.lang === lang.value)
  return props.limit > 0 ? list.slice(0, props.limit) : list
})

const label = computed(() =>
  lang.value === 'en'
    ? { title: 'Latest Insights', more: 'View all insights', empty: 'No insights yet.' }
    : { title: '资讯专题', more: '查看全部资讯专题', empty: '暂无资讯专题。' }
)
</script>

<style scoped>
.topic-stream {
  margin: 28px 0;
}
.topic-stream-head {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 12px;
  border-bottom: 1px solid var(--vp-c-divider);
  padding-bottom: 10px;
}
.topic-stream-title {
  margin: 0;
  font-size: 1.35rem;
  line-height: 1.4;
}
.topic-stream-more {
  font-size: 0.9rem;
  white-space: nowrap;
  color: var(--vp-c-brand-1);
  text-decoration: none;
}
.topic-stream-more:hover {
  text-decoration: underline;
}
.topic-stream-empty {
  color: var(--vp-c-text-2);
}
.topic-stream-list {
  list-style: none;
  margin: 0;
  padding: 0;
}
.topic-stream-item {
  border-bottom: 1px solid var(--vp-c-divider);
  padding: 14px 0;
}
.topic-stream-link {
  display: block;
  text-decoration: none;
  color: inherit;
}
.topic-stream-link:hover .topic-stream-name {
  color: var(--vp-c-brand-1);
}
.topic-stream-meta {
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 0.8rem;
  color: var(--vp-c-text-2);
  margin-bottom: 6px;
}
.topic-stream-tag {
  display: inline-block;
  padding: 1px 8px;
  border-radius: 4px;
  background: var(--vp-c-brand-soft);
  color: var(--vp-c-brand-1);
}
.topic-stream-name {
  margin: 0 0 4px;
  font-size: 1.05rem;
  line-height: 1.5;
  font-weight: 600;
}
.topic-stream-desc {
  margin: 0;
  font-size: 0.9rem;
  line-height: 1.6;
  color: var(--vp-c-text-2);
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
</style>
