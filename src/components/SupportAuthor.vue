<template>
  <div class="support-author">
    <p class="support-intro">{{ t.intro }}</p>

    <div class="support-grid">
      <div class="support-card">
        <h3>{{ t.wechatTitle }}</h3>
        <div class="support-img-wrap">
          <img v-if="wechatOk && wechat" :src="wechat" :alt="t.wechatTitle" @error="wechatOk = false" />
          <div v-else class="support-placeholder">{{ t.wechatPlaceholder }}</div>
        </div>
        <p>{{ t.wechatDesc }}</p>
      </div>

      <div class="support-card">
        <h3>{{ t.tipTitle }}</h3>
        <div class="support-img-wrap">
          <img v-if="tipOk && tip" :src="tip" :alt="t.tipTitle" @error="tipOk = false" />
          <div v-else class="support-placeholder">{{ t.tipPlaceholder }}</div>
        </div>
        <p>{{ t.tipDesc }}</p>
      </div>
    </div>

    <blockquote class="support-note">{{ t.note }}</blockquote>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useData } from 'vitepress'

const props = defineProps({
  wechat: { type: String, default: '/image/weixin-me.jpg' },
  tip: { type: String, default: '/image/weixin-pay.jpg' }
})
const wechatOk = ref(true)
const tipOk = ref(true)
const { localeIndex } = useData()

const I18N = {
  zh: {
    intro: '「金融茶馆」是个人作品，纯属兴趣与学习记录。若内容对你有帮助，欢迎加微信交流或自愿小额支持，你的鼓励是我持续更新的动力。',
    wechatTitle: '加微信交流',
    wechatPlaceholder: '图片加载失败：/image/weixin-me.jpg',
    wechatDesc: '内容勘误、技术交流与合作沟通。不提供投资咨询、不荐股、不带单、不建收费群。',
    tipTitle: '小费支持作者',
    tipPlaceholder: '图片加载失败：/image/weixin-pay.jpg',
    tipDesc: '自愿打赏，金额随意；仅用于支持创作，不换取任何分析、建议或服务。',
    note: '温馨提示：本站为个人非营利科普作品，非正式金融机构，不提供任何持牌服务；加微信或打赏均不构成投资建议，也不形成任何服务对价关系。市场有风险，决策需独立判断，详见免责声明。'
  },
  en: {
    intro: 'Financial Teahouse is a personal, non-commercial project for learning and sharing. If you find the content useful, feel free to connect on WeChat or leave a voluntary tip.',
    wechatTitle: 'Connect on WeChat',
    wechatPlaceholder: 'Image failed to load: /image/weixin-me.jpg',
    wechatDesc: 'For corrections, technical discussion and collaboration only. No investment advice, no stock picks, no signals, no paid groups.',
    tipTitle: 'Tip the Author',
    tipPlaceholder: 'Image failed to load: /image/weixin-pay.jpg',
    tipDesc: 'Voluntary and optional, any amount. Supports writing only and buys no analysis, advice or service.',
    note: 'Note: This is a personal, non-commercial educational site, not a licensed financial institution. Connecting or tipping does not constitute investment advice or create any service relationship. Markets are risky; decide independently. See the Disclaimer.'
  }
}
const t = computed(() => I18N[localeIndex.value] ? I18N[localeIndex.value] : I18N.zh)
</script>

<style scoped>
.support-author { max-width: 760px; margin: 16px 0; }
.support-intro { line-height: 1.8; }
.support-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 20px; margin: 24px 0; }
.support-card { border: 1px solid var(--vp-c-divider); border-radius: 8px; padding: 20px; text-align: center; }
.support-card h3 { margin: 0 0 14px; }
.support-img-wrap { width: 180px; height: 180px; margin: 0 auto 14px; display: flex; align-items: center; justify-content: center; }
.support-img-wrap img { max-width: 100%; max-height: 100%; }
.support-placeholder { width: 100%; height: 100%; border: 1px dashed var(--vp-c-divider); border-radius: 6px; display: flex; align-items: center; justify-content: center; padding: 12px; font-size: 12px; color: var(--vp-c-text-2); line-height: 1.6; }
.support-card p { font-size: 13px; line-height: 1.7; color: var(--vp-c-text-2); margin: 0; }
.support-note { border-left: 3px solid var(--vp-c-brand-1); padding: 10px 16px; margin: 24px 0; font-size: 13px; line-height: 1.8; color: var(--vp-c-text-2); }
</style>
