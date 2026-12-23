<script setup lang="ts">
import { ref, onMounted } from 'vue'
import axios from 'axios'

const rows = ref<any[]>([])

onMounted(async () => {
  try {
    const res = await axios.get('/api/v1/predictions/historical')
    rows.value = res.data
  } catch {
    rows.value = []
  }
})
</script>

<template>
  <div class="rounded-lg border border-slate-800 bg-slate-900/40 overflow-x-auto">
    <table class="w-full text-left text-xs">
      <thead class="border-b border-slate-800 text-slate-400">
        <tr>
          <th class="px-4 py-3">Company</th>
          <th class="px-4 py-3">Type</th>
          <th class="px-4 py-3">Listing Date</th>
          <th class="px-4 py-3">Issue Price</th>
          <th class="px-4 py-3">Listing Price</th>
          <th class="px-4 py-3">Actual Return</th>
        </tr>
      </thead>
      <tbody class="divide-y divide-slate-800/60">
        <tr v-if="rows.length === 0">
          <td colspan="6" class="px-4 py-8 text-center text-slate-400">No listed historical IPOs recorded yet.</td>
        </tr>
        <tr v-for="r in rows" :key="r.id">
          <td class="px-4 py-3 font-medium text-slate-100">{{ r.company_name }}</td>
          <td class="px-4 py-3 text-slate-300">{{ r.issue_type }}</td>
          <td class="px-4 py-3 text-slate-400">{{ r.listing_date || '—' }}</td>
          <td class="px-4 py-3 text-slate-300">{{ r.issue_price != null ? `₹${r.issue_price}` : '—' }}</td>
          <td class="px-4 py-3 text-slate-200">₹{{ r.actual_listing_price }}</td>
          <td class="px-4 py-3 font-semibold" :class="(r.actual_listing_gain_pct ?? 0) >= 0 ? 'text-emerald-400' : 'text-rose-400'">
            {{ r.actual_listing_gain_pct != null ? `${r.actual_listing_gain_pct >= 0 ? '+' : ''}${r.actual_listing_gain_pct}%` : '—' }}
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>
