<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import axios from 'axios'
import { useIpoStore } from '@/stores/ipoStore'

const store = useIpoStore()
const selectedIpoId = ref<number | null>(null)
const stage = ref('pre_open')
const runs = ref<any[]>([])
const actualInfo = ref<{ price: number | null; gain_pct: number | null }>({ price: null, gain_pct: null })
const error = ref<string | null>(null)

const actualForm = reactive({
  actual_listing_price: null as number | null,
  listing_date: '',
})

const loadRuns = async () => {
  if (!selectedIpoId.value) return
  error.value = null
  const res = await axios.get(`/api/v1/predictions/${selectedIpoId.value}`)
  runs.value = res.data.runs
  actualInfo.value = { price: res.data.actual_listing_price, gain_pct: res.data.actual_listing_gain_pct }
}

const generateRun = async () => {
  if (!selectedIpoId.value) return
  error.value = null
  try {
    await axios.post(`/api/v1/predictions/${selectedIpoId.value}/run`, { stage: stage.value })
    await loadRuns()
  } catch (err: any) {
    error.value = err?.response?.data?.error || 'Could not generate prediction run.'
  }
}

const saveActuals = async () => {
  if (!selectedIpoId.value || !actualForm.actual_listing_price) return
  await axios.post(`/api/v1/predictions/${selectedIpoId.value}/actuals`, {
    actual_listing_price: actualForm.actual_listing_price,
    listing_date: actualForm.listing_date || null,
  })
  actualForm.actual_listing_price = null
  actualForm.listing_date = ''
  await loadRuns()
}

onMounted(async () => {
  await store.fetchIpos()
  if (store.ipos.length > 0) {
    selectedIpoId.value = store.ipos[0].id
    await loadRuns()
  }
})
</script>

<template>
  <div class="space-y-6">
    <div class="flex flex-wrap items-center gap-3">
      <label class="text-xs text-slate-400">Select IPO:</label>
      <select v-model="selectedIpoId" @change="loadRuns" class="px-3 py-1.5 rounded bg-slate-900 border border-slate-800 text-xs text-slate-100">
        <option v-for="ipo in store.ipos" :key="ipo.id" :value="ipo.id">{{ ipo.company_name }}</option>
      </select>
      <select v-model="stage" class="px-3 py-1.5 rounded bg-slate-900 border border-slate-800 text-xs text-slate-100">
        <option value="pre_open">Stage 1: Pre-Open</option>
        <option value="during_subscription">Stage 2: During Subscription</option>
        <option value="pre_listing">Stage 3: Pre-Listing</option>
      </select>
      <button @click="generateRun" class="px-4 py-1.5 rounded bg-indigo-600 hover:bg-indigo-500 text-xs font-medium text-white">
        Generate New Prediction Snapshot
      </button>
    </div>

    <div v-if="error" class="p-3 rounded-md bg-rose-500/10 border border-rose-500/30 text-xs text-rose-300">
      {{ error }}
    </div>

    <!-- Record Post-Listing Actuals (Stage 4) -->
    <form @submit.prevent="saveActuals" class="p-4 rounded-lg border border-slate-800 bg-slate-900/40 flex flex-wrap gap-3 items-end">
      <div>
        <label class="block text-[11px] text-slate-400 mb-1">Actual Listing Price (₹)</label>
        <input v-model.number="actualForm.actual_listing_price" type="number" step="0.05" required class="px-2.5 py-1.5 rounded bg-slate-950 border border-slate-800 text-xs text-slate-100" />
      </div>
      <div>
        <label class="block text-[11px] text-slate-400 mb-1">Listing Date</label>
        <input v-model="actualForm.listing_date" type="date" class="px-2.5 py-1.5 rounded bg-slate-950 border border-slate-800 text-xs text-slate-100" />
      </div>
      <button type="submit" class="px-3 py-1.5 rounded bg-emerald-600 hover:bg-emerald-500 text-xs font-medium text-white">
        Record Actual Listing
      </button>
      <div v-if="actualInfo.price !== null" class="ml-auto text-xs text-emerald-300">
        Actual Listed: <strong>₹{{ actualInfo.price }}</strong>
        <span v-if="actualInfo.gain_pct !== null">({{ actualInfo.gain_pct >= 0 ? '+' : '' }}{{ actualInfo.gain_pct }}%)</span>
      </div>
    </form>

    <!-- Immutable Snapshot History -->
    <div class="rounded-lg border border-slate-800 bg-slate-900/40 overflow-x-auto">
      <table class="w-full text-left text-xs">
        <thead class="border-b border-slate-800 text-slate-400">
          <tr>
            <th class="px-4 py-3">Run / Timestamp</th>
            <th class="px-4 py-3">Stage</th>
            <th class="px-4 py-3">Bearish</th>
            <th class="px-4 py-3">Base</th>
            <th class="px-4 py-3">Bullish</th>
            <th class="px-4 py-3">Confidence</th>
            <th class="px-4 py-3">Model</th>
          </tr>
        </thead>
        <tbody class="divide-y divide-slate-800/60">
          <tr v-if="runs.length === 0">
            <td colspan="7" class="px-4 py-6 text-center text-slate-400">No prediction runs yet. Each run is immutable and preserved for snapshot comparison.</td>
          </tr>
          <tr v-for="r in runs" :key="r.id">
            <td class="px-4 py-3 text-slate-300">#{{ r.id }} · {{ new Date(r.created_at).toLocaleString() }}</td>
            <td class="px-4 py-3 uppercase text-[10px] text-slate-300">{{ r.stage }}</td>
            <td class="px-4 py-3 text-rose-300">₹{{ r.bearish_price }}</td>
            <td class="px-4 py-3 font-semibold text-indigo-300">₹{{ r.base_price }}</td>
            <td class="px-4 py-3 text-emerald-300">₹{{ r.bullish_price }}</td>
            <td class="px-4 py-3 text-slate-300">{{ r.inputs_snapshot?.confidence ?? '—' }}</td>
            <td class="px-4 py-3 font-mono text-[11px] text-slate-400">{{ r.model_version }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>
