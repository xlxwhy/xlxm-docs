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
import { ref, onMounted, onBeforeUnmount } from 'vue'

defineProps({
  padding: {
    type: [String],
    default: 'article'
  }
})

const insEl = ref(null)
let disposed = false
let pushed = false
let rafId = 0

// 每次路由切换由父级 :key 触发重新挂载，仅对新 <ins> 请求一次广告；
// 不在同一广告位重复 push，也不做定时刷新（符合 AdSense SPA 与广告刷新政策）。
// SPA 切换时容器可能尚未完成布局，若宽度不足 AdSense 会因 availableWidth=0 静默丢弃请求，
// 故等到容器有足够宽度后再单次 push（仅等待布局就绪，最多 10 帧，不是广告刷新）。
onMounted(() => {
  const ins = insEl.value
  if (!ins || ins.getAttribute('data-adsbygoogle-status')) return

  const tryPush = (frames = 0) => {
    if (disposed || pushed) return
    const el = insEl.value
    if (!el || el !== ins || el.getAttribute('data-adsbygoogle-status')) return
    // 响应式广告要求容器宽度 >= 250px；不足时等下一帧布局（上限 10 帧）
    if (el.offsetWidth < 250 && frames < 10) {
      rafId = requestAnimationFrame(() => tryPush(frames + 1))
      return
    }
    pushed = true
    try {
      ;(window.adsbygoogle = window.adsbygoogle || []).push({})
    } catch (e) {
      console.error('[AdSense]', e)
    }
  }

  rafId = requestAnimationFrame(() => tryPush(0))
})

onBeforeUnmount(() => {
  disposed = true
  if (rafId) cancelAnimationFrame(rafId)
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
