import { createContentLoader } from 'vitepress'

function formatDate(v) {
  if (!v) return ''
  if (v instanceof Date) return v.toISOString().slice(0, 10)
  return String(v).slice(0, 10)
}

// 自动从五大板块科普文章生成首页卡片数据，新增文章无需手改首页
// 输出按 lang + section 分组所需的扁平列表，由 HomePortal.vue 消费
export default createContentLoader('{zh,en}/finance/{stock,fund,futures,metal,crypto}/*.md', {
  transform(raw) {
    return raw
      .filter((p) => !p.url.endsWith('/') && !p.url.endsWith('/index.html'))
      .map((p) => {
        const m = p.url.match(/^\/(en|zh)\/finance\/([^/]+)\//)
        return {
          url: p.url,
          title: p.frontmatter.title || '',
          description: p.frontmatter.description || '',
          date: formatDate(p.frontmatter.date),
          lang: m && m[1] === 'en' ? 'en' : 'zh',
          section: m ? m[2] : ''
        }
      })
      .sort((a, b) => (b.date || '').localeCompare(a.date || ''))
  }
})
