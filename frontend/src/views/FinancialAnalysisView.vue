<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import axios from 'axios'
import { useIpoStore } from '@/stores/ipoStore'

const store = useIpoStore()
const selectedIpoId = ref<number | null>(null)
const rows = ref<any[]>([])

const form = reactive({
  fiscal_year: 'FY25',
  revenue_cr: null as number | null,
  ebitda_cr: null as number | null,
  pat_cr: null as number | null,
  net_worth_cr: null as number | null,
  total_debt_cr: null as number | null,
  eps: null as number | null,
  roe_pct: null as number | null,
  roce_pct: null as number | null,
})

const loadFinancials = async () => {
  if (!selectedIpoId.value) return
  const res = await axios.get(`/api/v1/financials/${selectedIpoId.value}`)
  rows.value = res.data
}

const addFinancial = async () => {
  if (!selectedIpoId.value) return
  await axios.post(`/api/v1/financials/${selectedIpoId.value}`, form)
  await loadFinancials()
}

onMounted(async () => {
  await store.fetchIpos()
  if (store.ipos.length > 0) {
    selectedIpoId.value = store.ipos[0].id
    await loadFinancials()
  }
})
</script>

<template>
  <div class="space-y-6">
    <div class="flex items-center gap-3">
      <label class="text-xs text-slate-400">Select IPO:</label>
      <select v-model="selectedIpoId" @change="loadFinancials" class="px-3 py-1.5 rounded bg-slate-900 border border-slate-800 text-xs text-slate-100">
        <option v-for="ipo in store.ipos" :key="ipo.id" :value="ipo.id">{{ ipo.company_name }}</option>
      </select>
    </div>

    <form @submit.prevent="addFinancial" class="p-4 rounded-lg border border-slate-800 bg-slate-900/40 grid grid-cols-2 md:grid-cols-5 gap-3 items-end">
      <div>
        <label class="block text-[11px] text-slate-400 mb-1">Fiscal Year</label>
        <input v-model="form.fiscal_year" required class="w-full px-2.5 py-1.5 rounded bg-slate-950 border border-slate-800 text-xs text-slate-100" />
      </div>
      <div>
        <label class="block text-[11px] text-slate-400 mb-1">Revenue (Cr)</label>
        <input v-model.number="form.revenue_cr" type="number" step="0.01" class="w-full px-2.5 py-1.5 rounded bg-slate-950 border border-slate-800 text-xs text-slate-100" />
      </div>
      <div>
        <label class="block text-[11px] text-slate-400 mb-1">PAT (Cr)</label>
        <input v-model.number="form.pat_cr" type="number" step="0.01" class="w-full px-2.5 py-1.5 rounded bg-slate-950 border border-slate-800 text-xs text-slate-100" />
      </div>
      <div>
        <label class="block text-[11px] text-slate-400 mb-1">ROE (%)</label>
        <input v-model.number="form.roe_pct" type="number" step="0.1" class="w-full px-2.5 py-1.5 rounded bg-slate-950 border border-slate-800 text-xs text-slate-100" />
      </div>
      <div>
        <label class="block text-[11px] text-slate-400 mb-1">EPS (₹)</label>
        <input v-model.number="form.eps" type="number" step="0.01" class="w-full px-2.5 py-1.5 rounded bg-slate-950 border border-slate-800 text-xs text-slate-100" />
      </div>
      <button type="submit" class="px-3 py-1.5 rounded bg-indigo-600 hover:bg-indigo-500 text-xs font-medium text-white">
        Add Financial Year
      </button>
    </form>

    <div class="rounded-lg border border-slate-800 bg-slate-900/40 overflow-x-auto">
      <table class="w-full text-left text-xs">
        <thead class="border-b border-slate-800 text-slate-400">
          <tr>
            <th class="px-4 py-3">FY</th>
            <th class="px-4 py-3">Revenue (Cr)</th>
            <th class="px-4 py-3">PAT (Cr)</th>
            <th class="px-4 py-3">ROE (%)</th>
            <th class="px-4 py-3">EPS (₹)</th>
          </tr>
        </thead>
        <tbody class="divide-y divide-slate-800/60">
          <tr v-if="rows.length === 0">
            <td colspan="5" class="px-4 py-6 text-center text-slate-400">No financial statements recorded.</td>
          </tr>
          <tr v-for="r in rows" :key="r.id">
            <td class="px-4 py-3 font-medium text-slate-100">{{ r.fiscal_year }}</td>
            <td class="px-4 py-3 text-slate-300">{{ r.revenue_cr ?? '—' }}</td>
            <td class="px-4 py-3 text-slate-300">{{ r.pat_cr ?? '—' }}</td>
            <td class="px-4 py-3 text-slate-300">{{ r.roe_pct ?? '—' }}</td>
            <td class="px-4 py-3 text-slate-300">{{ r.eps ?? '—' }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>
