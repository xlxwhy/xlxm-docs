import { createContentLoader } from 'vitepress'

function formatDate(v) {
  if (!v) return ''
  if (v instanceof Date) return v.toISOString().slice(0, 10)
  return String(v).slice(0, 10)
}

// 自动从专题 frontmatter 生成专题流数据，新增专题无需手改首页/列表
// 按 lang 区分中英文，按 date 倒序（最新在前）
export default createContentLoader('{zh,en}/finance/topics/*.md', {
  transform(raw) {
    return raw
      .filter((p) => !p.url.endsWith('/topics/') && !p.url.endsWith('/topics/index.html'))
      .map((p) => ({
        url: p.url,
        title: p.frontmatter.title || '',
        description: p.frontmatter.description || '',
        date: formatDate(p.frontmatter.date),
        category: p.frontmatter.category || '',
        tags: Array.isArray(p.frontmatter.tags) ? p.frontmatter.tags : [],
        lang: p.url.startsWith('/en/') ? 'en' : 'zh'
      }))
      .sort((a, b) => (b.date || '').localeCompare(a.date || ''))
  }
})
