<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import axios from 'axios'
import { useIpoStore } from '@/stores/ipoStore'

const store = useIpoStore()
const selectedIpoId = ref<number | null>(null)
const records = ref<any[]>([])
const momentum = ref<any>(null)
const anchors = ref<any[]>([])

const subForm = reactive({
  qib_times: null as number | null,
  nii_times: null as number | null,
  retail_times: null as number | null,
  employee_times: null as number | null,
  shareholder_times: null as number | null,
  total_times: null as number | null,
  source: 'Manual Entry',
  is_final: false,
})

const anchorForm = reactive({
  investor_name: '',
  amount_cr: null as number | null,
  allocation_pct: null as number | null,
  lock_in_end_date: '',
  source: 'Exchange Filing',
})

const loadData = async () => {
  if (!selectedIpoId.value) return
  const [subRes, ancRes] = await Promise.all([
    axios.get(`/api/v1/subscriptions/${selectedIpoId.value}`),
    axios.get(`/api/v1/subscriptions/${selectedIpoId.value}/anchors`),
  ])
  records.value = subRes.data.records
  momentum.value = subRes.data.momentum
  anchors.value = ancRes.data
}

const addSubscription = async () => {
  if (!selectedIpoId.value) return
  await axios.post(`/api/v1/subscriptions/${selectedIpoId.value}`, subForm)
  subForm.qib_times = null
  subForm.nii_times = null
  subForm.retail_times = null
  subForm.employee_times = null
  subForm.shareholder_times = null
  subForm.total_times = null
  subForm.is_final = false
  await loadData()
}

const addAnchor = async () => {
  if (!selectedIpoId.value || !anchorForm.investor_name) return
  await axios.post(`/api/v1/subscriptions/${selectedIpoId.value}/anchors`, {
    ...anchorForm,
    lock_in_end_date: anchorForm.lock_in_end_date || null,
  })
  anchorForm.investor_name = ''
  anchorForm.amount_cr = null
  anchorForm.allocation_pct = null
  anchorForm.lock_in_end_date = ''
  await loadData()
}

const fmt = (v: number | null | undefined) => (v !== null && v !== undefined ? `${v}x` : 'N/A')

onMounted(async () => {
  await store.fetchIpos()
  if (store.ipos.length > 0) {
    selectedIpoId.value = store.ipos[0].id
    await loadData()
  }
})
</script>

<template>
  <div class="space-y-6">
    <div class="flex flex-wrap items-center justify-between gap-3">
      <div class="flex items-center gap-2">
        <label class="text-xs text-slate-400">Select IPO:</label>
        <select v-model="selectedIpoId" @change="loadData" class="px-3 py-1.5 rounded bg-slate-900 border border-slate-800 text-xs text-slate-100">
          <option v-for="ipo in store.ipos" :key="ipo.id" :value="ipo.id">{{ ipo.company_name }}</option>
        </select>
      </div>
      <div v-if="momentum" class="text-xs px-3 py-1 rounded-full bg-indigo-500/15 border border-indigo-500/30 text-indigo-300">
        Momentum: {{ momentum.total_delta_times >= 0 ? '+' : '' }}{{ momentum.total_delta_times }}x
      </div>
    </div>

    <!-- Subscription Entry Form -->
    <form @submit.prevent="addSubscription" class="p-4 rounded-lg border border-slate-800 bg-slate-900/40 space-y-3">
      <h3 class="text-xs font-semibold uppercase tracking-wider text-slate-300">Record Subscription Snapshot</h3>
      <div class="grid grid-cols-2 md:grid-cols-4 lg:grid-cols-7 gap-3 items-end">
        <div>
          <label class="block text-[11px] text-slate-400 mb-1">QIB (x)</label>
          <input v-model.number="subForm.qib_times" type="number" step="0.01" class="w-full px-2.5 py-1.5 rounded bg-slate-950 border border-slate-800 text-xs text-slate-100" />
        </div>
        <div>
          <label class="block text-[11px] text-slate-400 mb-1">NII (x)</label>
          <input v-model.number="subForm.nii_times" type="number" step="0.01" class="w-full px-2.5 py-1.5 rounded bg-slate-950 border border-slate-800 text-xs text-slate-100" />
        </div>
        <div>
          <label class="block text-[11px] text-slate-400 mb-1">Retail (x)</label>
          <input v-model.number="subForm.retail_times" type="number" step="0.01" class="w-full px-2.5 py-1.5 rounded bg-slate-950 border border-slate-800 text-xs text-slate-100" />
        </div>
        <div>
          <label class="block text-[11px] text-slate-400 mb-1">Employee (x)</label>
          <input v-model.number="subForm.employee_times" type="number" step="0.01" class="w-full px-2.5 py-1.5 rounded bg-slate-950 border border-slate-800 text-xs text-slate-100" />
        </div>
        <div>
          <label class="block text-[11px] text-slate-400 mb-1">Total (x)</label>
          <input v-model.number="subForm.total_times" type="number" step="0.01" class="w-full px-2.5 py-1.5 rounded bg-slate-950 border border-slate-800 text-xs text-slate-100" />
        </div>
        <div>
          <label class="block text-[11px] text-slate-400 mb-1">Source</label>
          <input v-model="subForm.source" class="w-full px-2.5 py-1.5 rounded bg-slate-950 border border-slate-800 text-xs text-slate-100" />
        </div>
        <button type="submit" class="px-3 py-1.5 rounded bg-indigo-600 hover:bg-indigo-500 text-xs font-medium text-white">
          Save Snapshot
        </button>
      </div>
    </form>

    <!-- Subscription History Table -->
    <div class="rounded-lg border border-slate-800 bg-slate-900/40 overflow-x-auto">
      <table class="w-full text-left text-xs">
        <thead class="border-b border-slate-800 text-slate-400">
          <tr>
            <th class="px-4 py-3">Timestamp</th>
            <th class="px-4 py-3">QIB</th>
            <th class="px-4 py-3">NII</th>
            <th class="px-4 py-3">Retail</th>
            <th class="px-4 py-3">Employee</th>
            <th class="px-4 py-3">Total</th>
            <th class="px-4 py-3">Source</th>
          </tr>
        </thead>
        <tbody class="divide-y divide-slate-800/60">
          <tr v-if="records.length === 0">
            <td colspan="7" class="px-4 py-6 text-center text-slate-400">No subscription observations recorded. Unavailable values are never shown as zero.</td>
          </tr>
          <tr v-for="r in records" :key="r.id">
            <td class="px-4 py-3 text-slate-400">{{ new Date(r.observed_at).toLocaleString() }}</td>
            <td class="px-4 py-3 text-slate-200">{{ fmt(r.qib_times) }}</td>
            <td class="px-4 py-3 text-slate-200">{{ fmt(r.nii_times) }}</td>
            <td class="px-4 py-3 text-slate-200">{{ fmt(r.retail_times) }}</td>
            <td class="px-4 py-3 text-slate-200">{{ fmt(r.employee_times) }}</td>
            <td class="px-4 py-3 font-semibold text-indigo-300">{{ fmt(r.total_times) }}</td>
            <td class="px-4 py-3 text-slate-400">{{ r.source }}</td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- Anchor Allocations -->
    <div class="space-y-3">
      <h3 class="text-xs font-semibold uppercase tracking-wider text-slate-300">Anchor Allocations</h3>
      <form @submit.prevent="addAnchor" class="p-4 rounded-lg border border-slate-800 bg-slate-900/40 grid grid-cols-1 md:grid-cols-5 gap-3 items-end">
        <div class="md:col-span-2">
          <label class="block text-[11px] text-slate-400 mb-1">Investor Name</label>
          <input v-model="anchorForm.investor_name" required class="w-full px-2.5 py-1.5 rounded bg-slate-950 border border-slate-800 text-xs text-slate-100" placeholder="e.g. SBI Mutual Fund" />
        </div>
        <div>
          <label class="block text-[11px] text-slate-400 mb-1">Amount (Cr)</label>
          <input v-model.number="anchorForm.amount_cr" type="number" step="0.01" class="w-full px-2.5 py-1.5 rounded bg-slate-950 border border-slate-800 text-xs text-slate-100" />
        </div>
        <div>
          <label class="block text-[11px] text-slate-400 mb-1">Lock-in End</label>
          <input v-model="anchorForm.lock_in_end_date" type="date" class="w-full px-2.5 py-1.5 rounded bg-slate-950 border border-slate-800 text-xs text-slate-100" />
        </div>
        <button type="submit" class="px-3 py-1.5 rounded bg-slate-700 hover:bg-slate-600 text-xs font-medium text-white">
          Add Anchor
        </button>
      </form>
      <div class="rounded-lg border border-slate-800 bg-slate-900/40 overflow-x-auto">
        <table class="w-full text-left text-xs">
          <thead class="border-b border-slate-800 text-slate-400">
            <tr>
              <th class="px-4 py-2.5">Investor</th>
              <th class="px-4 py-2.5">Amount (Cr)</th>
              <th class="px-4 py-2.5">Lock-in End</th>
              <th class="px-4 py-2.5">Source</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-slate-800/60">
            <tr v-if="anchors.length === 0">
              <td colspan="4" class="px-4 py-5 text-center text-slate-400">No anchor allocation records yet.</td>
            </tr>
            <tr v-for="a in anchors" :key="a.id">
              <td class="px-4 py-2.5 text-slate-100">{{ a.investor_name }}</td>
              <td class="px-4 py-2.5 text-slate-300">{{ a.amount_cr ?? 'N/A' }}</td>
              <td class="px-4 py-2.5 text-slate-300">{{ a.lock_in_end_date || 'N/A' }}</td>
              <td class="px-4 py-2.5 text-slate-400">{{ a.source }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>
