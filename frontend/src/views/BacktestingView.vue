<script setup lang="ts">
import { ref, onMounted } from 'vue'
import axios from 'axios'

const evalData = ref<any>(null)

onMounted(async () => {
  try {
    const res = await axios.get('/api/v1/predictions/evaluation')
    evalData.value = res.data
  } catch {
    evalData.value = null
  }
})
</script>

<template>
  <div class="space-y-6">
    <div v-if="evalData" class="grid grid-cols-2 md:grid-cols-4 gap-4">
      <div class="p-4 rounded-lg border border-slate-800 bg-slate-900/50">
        <p class="text-[11px] text-slate-400">Sample Size</p>
        <p class="mt-1 text-lg font-semibold text-slate-100">{{ evalData.sample_size }}</p>
      </div>
      <div class="p-4 rounded-lg border border-slate-800 bg-slate-900/50">
        <p class="text-[11px] text-slate-400">MAE (₹)</p>
        <p class="mt-1 text-lg font-semibold text-indigo-300">{{ evalData.metrics ? `₹${evalData.metrics.mae_inr}` : 'N/A' }}</p>
      </div>
      <div class="p-4 rounded-lg border border-slate-800 bg-slate-900/50">
        <p class="text-[11px] text-slate-400">RMSE (₹)</p>
        <p class="mt-1 text-lg font-semibold text-indigo-300">{{ evalData.metrics ? `₹${evalData.metrics.rmse_inr}` : 'N/A' }}</p>
      </div>
      <div class="p-4 rounded-lg border border-slate-800 bg-slate-900/50">
        <p class="text-[11px] text-slate-400">Directional Accuracy</p>
        <p class="mt-1 text-lg font-semibold text-emerald-300">
          {{ evalData.metrics ? `${evalData.metrics.directional_accuracy_pct}%` : 'N/A' }}
        </p>
      </div>
    </div>

    <div v-if="evalData" class="p-4 rounded-lg border border-slate-800 bg-slate-900/40 text-xs text-slate-300 flex items-center justify-between">
      <span>{{ evalData.note }}</span>
      <span
        class="px-2 py-0.5 rounded-full text-[10px] uppercase"
        :class="evalData.sufficient_for_ml ? 'bg-emerald-500/20 text-emerald-300' : 'bg-amber-500/20 text-amber-300'"
      >
        {{ evalData.sufficient_for_ml ? 'ML Ready' : 'Insufficient Data' }}
      </span>
    </div>

    <div v-if="evalData?.comparisons?.length" class="rounded-lg border border-slate-800 bg-slate-900/40 overflow-x-auto">
      <table class="w-full text-left text-xs">
        <thead class="border-b border-slate-800 text-slate-400">
          <tr>
            <th class="px-4 py-3">Company</th>
            <th class="px-4 py-3">Predicted Base</th>
            <th class="px-4 py-3">Actual Price</th>
            <th class="px-4 py-3">Error (₹)</th>
            <th class="px-4 py-3">Direction</th>
            <th class="px-4 py-3">In Interval</th>
          </tr>
        </thead>
        <tbody class="divide-y divide-slate-800/60">
          <tr v-for="c in evalData.comparisons" :key="c.run_id">
            <td class="px-4 py-3 font-medium text-slate-100">{{ c.company_name }}</td>
            <td class="px-4 py-3 text-indigo-300">₹{{ c.predicted_base }}</td>
            <td class="px-4 py-3 text-slate-200">₹{{ c.actual_listing_price }}</td>
            <td class="px-4 py-3 text-slate-300">{{ c.error_inr >= 0 ? '+' : '' }}{{ c.error_inr }}</td>
            <td class="px-4 py-3" :class="c.direction_correct ? 'text-emerald-400' : 'text-rose-400'">
              {{ c.direction_correct ? 'Hit' : 'Miss' }}
            </td>
            <td class="px-4 py-3" :class="c.in_interval ? 'text-emerald-400' : 'text-amber-400'">
              {{ c.in_interval ? 'Yes' : 'No' }}
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>
