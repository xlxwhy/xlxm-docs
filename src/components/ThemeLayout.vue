<!--.vitepress/theme/MyLayout.vue-->
<script setup>
import { useData } from 'vitepress'
import { watch } from 'vue'
import DefaultTheme from 'vitepress/theme'

const { page, frontmatter, localeIndex } = useData()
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
        <GoogleAdsense :padding="frontmatter.googleAdsensePadding" />
      </div>
    </template>
  </Layout>
</template>
