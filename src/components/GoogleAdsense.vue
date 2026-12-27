<template>
    <div :class="'ad-container  ad-container-' + padding">
        <div class="ad-content">
            <!-- 模向广告；adsbygoogle.js 由 .vitepress/config.js 全局只加载一次 -->
            <ins ref="slotEl" class="adsbygoogle" style="display:block" data-ad-client="ca-pub-6579111049316949"
                data-ad-slot="8705179855" data-ad-format="auto" data-full-width-responsive="true"></ins>
        </div>
    </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'

defineProps({
    padding: {
        type: String,
        default: "article"
    },
})

const slotEl = ref(null)

// 合规：每个新建广告位只随真实页面导航 push 一次，禁止重复 push 或定时刷新
onMounted(() => {
    const el = slotEl.value
    if (!el || el.dataset.adsbygoogleStatus) return
    try {
        ;(window.adsbygoogle = window.adsbygoogle || []).push({})
    } catch (e) {
        // 广告脚本被拦截时不影响正文阅读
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
