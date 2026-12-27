// .vitepress/theme/index.js
import DefaultTheme from 'vitepress/theme' 
import qrcode from '../../../src/components/qrcode.vue'
import ThemeLayout from '../../../src/components/ThemeLayout.vue'
import GoogleAdsense from '../../../src/components/GoogleAdsense.vue'
import SupportAuthor from '../../../src/components/SupportAuthor.vue'
import TopicStream from '../../../src/components/TopicStream.vue'
import HomePortal from '../../../src/components/HomePortal.vue'
import SectionArticles from '../../../src/components/SectionArticles.vue'
import RelatedArticles from '../../../src/components/RelatedArticles.vue'

export default {
  extends: DefaultTheme,
  // override the Layout with a wrapper component that
  // injects the slots
  Layout: ThemeLayout,
  enhanceApp({ app }) {
    app.component('qrcode', qrcode)
    app.component('GoogleAdsense', GoogleAdsense)
    app.component('SupportAuthor', SupportAuthor)
    app.component('TopicStream', TopicStream)
    app.component('HomePortal', HomePortal)
    app.component('SectionArticles', SectionArticles)
    app.component('RelatedArticles', RelatedArticles)
  }
}

