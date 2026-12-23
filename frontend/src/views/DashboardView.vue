<script setup lang="ts">
import { ref, onMounted } from 'vue'
import axios from 'axios'

const apiStatus = ref<'checking' | 'ok' | 'offline'>('checking')

onMounted(async () => {
  try {
    const res = await axios.get('/api/v1/health')
    apiStatus.value = res.data?.status === 'ok' ? 'ok' : 'offline'
  } catch {
    apiStatus.value = 'offline'
  }
})
</script>

<template>
  <div class="space-y-6">
    <div class="grid grid-cols-1 md:grid-cols-4 gap-4">
      <div class="p-4 rounded-lg border border-slate-800 bg-slate-900/50">
        <p class="text-xs text-slate-400">Backend API</p>
        <p class="mt-1 text-lg font-semibold" :class="apiStatus === 'ok' ? 'text-emerald-400' : 'text-amber-400'">
          {{ apiStatus === 'ok' ? 'Connected' : apiStatus === 'checking' ? 'Checking...' : 'Offline (Start Flask)' }}
        </p>
      </div>
      <div class="p-4 rounded-lg border border-slate-800 bg-slate-900/50">
        <p class="text-xs text-slate-400">Active IPOs</p>
        <p class="mt-1 text-lg font-semibold text-slate-100">0</p>
      </div>
      <div class="p-4 rounded-lg border border-slate-800 bg-slate-900/50">
        <p class="text-xs text-slate-400">Prediction Runs</p>
        <p class="mt-1 text-lg font-semibold text-slate-100">0</p>
      </div>
      <div class="p-4 rounded-lg border border-slate-800 bg-slate-900/50">
        <p class="text-xs text-slate-400">GMP Observations</p>
        <p class="mt-1 text-lg font-semibold text-slate-400">Not Available</p>
      </div>
    </div>

    <div class="p-6 rounded-lg border border-slate-800 bg-slate-900/40">
      <h2 class="text-sm font-semibold text-slate-100">Phase 1 Foundation Ready</h2>
      <p class="mt-1 text-xs text-slate-400">
        Core monorepo, Flask + SQLAlchemy models, and Vue 3 + TypeScript + Tailwind terminal shell are initialized.
      </p>
    </div>
  </div>
</template>
