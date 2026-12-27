<!--.vitepress/theme/MyLayout.vue-->
<script setup>
import { useData, useRoute } from 'vitepress'
import { watch } from 'vue'
import DefaultTheme from 'vitepress/theme'

const { page, frontmatter, localeIndex } = useData()
const route = useRoute()
const { Layout } = DefaultTheme

// 记录用户手动选择的语言，避免下次访问被自动识别覆盖
watch(localeIndex, (val) => {
  try { localStorage.setItem('jr_xg_lang', val === 'root' ? 'zh' : 'en') } catch (e) {}
}, { immediate: true })
</script>

<template>
  <Layout>
    <template #doc-top>
      <div v-if="!frontmatter.hideAdContent">
        <!-- :key 保证 SPA 站内跳转时销毁重建广告位，随真实 PV 刷新 -->
        <GoogleAdsense :key="'top-' + route.path" :padding="frontmatter.googleAdsensePadding" />
      </div>
    </template>
    <template #doc-footer-before>
      <RelatedArticles v-if="frontmatter.relatedArticles !== false" />
    </template>
  </Layout>
</template>
