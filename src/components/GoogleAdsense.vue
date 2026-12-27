<template>
  <div :class="'ad-container  ad-container-' + padding">
    <div class="ad-content">
      <!-- adsbygoogle.js 已在 config.js head 全局加载一次，此处不再重复引入 -->
      <ins ref="insEl" class="adsbygoogle" style="display:block"
        data-ad-client="ca-pub-6579111049316949"
        data-ad-slot="8705179855"
        data-ad-format="auto"
        data-full-width-responsive="true"></ins>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, nextTick } from 'vue'

defineProps({
  padding: {
    type: [String],
    default: 'article'
  }
})

const insEl = ref(null)

// 每次路由切换由父级 :key 触发重新挂载，仅对新 <ins> 请求一次广告；
// 不在同一广告位重复 push，也不做定时刷新（符合 AdSense SPA 与广告刷新政策）
onMounted(async () => {
  await nextTick()
  const ins = insEl.value
  if (!ins || ins.getAttribute('data-adsbygoogle-status')) return
  try {
    ;(window.adsbygoogle = window.adsbygoogle || []).push({})
  } catch (e) {
    console.error('[AdSense]', e)
  }
})
</script>

<style lang="scss">
.ad-container {
    display: flex;
    justify-content: center;

    .ad-content {
        max-width: 850px;
        width: 800px;
    }
}
.ad-container-home {
    padding: 0px;
}
.ad-container-article {
    padding-right: 0px;
}

/* 针对屏幕宽度大于1200px的设备 */
@media (min-width: 1200px) {
    .ad-container-article {
        padding-right: 255px;
    }
}
</style>
