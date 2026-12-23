<script setup lang="ts">
import { useRoute } from 'vue-router'
const route = useRoute()
</script>

<template>
  <div class="p-6 rounded-lg border border-slate-800 bg-slate-900/40">
    <h2 class="text-base font-semibold text-slate-100">{{ route.meta.title }}</h2>
    <p class="mt-1 text-xs text-slate-400">
      This module is scheduled for implementation in upcoming phases.
    </p>
  </div>
</template>
