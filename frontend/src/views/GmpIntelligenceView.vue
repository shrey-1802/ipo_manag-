<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import axios from 'axios'
import { useIpoStore } from '@/stores/ipoStore'
import { AlertTriangle } from 'lucide-vue-next'

const store = useIpoStore()
const selectedIpoId = ref<number | null>(null)
const data = ref<any>(null)

const form = reactive({
  source: '',
  gmp_inr: null as number | null,
  confidence: 'medium',
  is_verified: false,
  notes: '',
})

const loadGmp = async () => {
  if (!selectedIpoId.value) return
  const res = await axios.get(`/api/v1/gmp/${selectedIpoId.value}`)
  data.value = res.data
}

const addObservation = async () => {
  if (!selectedIpoId.value || !form.source) return
  await axios.post(`/api/v1/gmp/${selectedIpoId.value}`, form)
  form.source = ''
  form.gmp_inr = null
  form.notes = ''
  form.is_verified = false
  await loadGmp()
}

onMounted(async () => {
  await store.fetchIpos()
  if (store.ipos.length > 0) {
    selectedIpoId.value = store.ipos[0].id
    await loadGmp()
  }
})
</script>

<template>
  <div class="space-y-6">
    <div class="flex flex-wrap items-center justify-between gap-3">
      <div class="flex items-center gap-2">
        <label class="text-xs text-slate-400">Select IPO:</label>
        <select v-model="selectedIpoId" @change="loadGmp" class="px-3 py-1.5 rounded bg-slate-900 border border-slate-800 text-xs text-slate-100">
          <option v-for="ipo in store.ipos" :key="ipo.id" :value="ipo.id">{{ ipo.company_name }}</option>
        </select>
      </div>
      <div
        v-if="data?.summary"
        class="px-3 py-1 rounded-full text-xs border"
        :class="
          data.summary.has_conflict
            ? 'bg-rose-500/15 border-rose-500/30 text-rose-300'
            : data.summary.has_stale
              ? 'bg-amber-500/15 border-amber-500/30 text-amber-300'
              : data.summary.available
                ? 'bg-emerald-500/15 border-emerald-500/30 text-emerald-300'
                : 'bg-slate-800 border-slate-700 text-slate-400'
        "
      >
        Status: {{ data.summary.status }}
      </div>
    </div>

    <!-- Conflict / Warning Banner -->
    <div
      v-if="data?.summary?.has_conflict"
      class="p-3 rounded-lg border border-rose-500/40 bg-rose-500/10 flex items-center gap-2 text-xs text-rose-200"
    >
      <AlertTriangle class="w-4 h-4 shrink-0" />
      <span>
        Conflicting sources detected: spread of ₹{{ data.summary.stats.spread_inr }}
        <span v-if="data.summary.stats.spread_pct !== null">({{ data.summary.stats.spread_pct }}% of reference price)</span>.
        Values are shown separately per source.
      </span>
    </div>

    <!-- Summary Cards -->
    <div v-if="data?.summary" class="grid grid-cols-2 md:grid-cols-4 gap-4">
      <div class="p-4 rounded-lg border border-slate-800 bg-slate-900/50">
        <p class="text-[11px] text-slate-400">Median GMP</p>
        <p class="mt-1 text-lg font-semibold text-slate-100">
          {{ data.summary.stats ? `₹${data.summary.stats.median_inr}` : 'Not Available' }}
        </p>
      </div>
      <div class="p-4 rounded-lg border border-slate-800 bg-slate-900/50">
        <p class="text-[11px] text-slate-400">Median GMP %</p>
        <p class="mt-1 text-lg font-semibold text-indigo-300">
          {{ data.summary.stats?.median_gmp_pct != null ? `${data.summary.stats.median_gmp_pct}%` : '—' }}
        </p>
      </div>
      <div class="p-4 rounded-lg border border-slate-800 bg-slate-900/50">
        <p class="text-[11px] text-slate-400">Quote-Derived Implied Price</p>
        <p class="mt-1 text-lg font-semibold text-slate-100">
          {{ data.summary.stats?.median_implied_price != null ? `₹${data.summary.stats.median_implied_price}` : '—' }}
        </p>
      </div>
      <div class="p-4 rounded-lg border border-slate-800 bg-slate-900/50">
        <p class="text-[11px] text-slate-400">Range (Min / Max)</p>
        <p class="mt-1 text-lg font-semibold text-slate-100">
          {{ data.summary.stats ? `₹${data.summary.stats.min_inr} – ₹${data.summary.stats.max_inr}` : '—' }}
        </p>
      </div>
    </div>

    <!-- Add GMP Observation -->
    <form @submit.prevent="addObservation" class="p-4 rounded-lg border border-slate-800 bg-slate-900/40 grid grid-cols-1 md:grid-cols-5 gap-3 items-end">
      <div>
        <label class="block text-[11px] text-slate-400 mb-1">Source (Required)</label>
        <input v-model="form.source" required class="w-full px-2.5 py-1.5 rounded bg-slate-950 border border-slate-800 text-xs text-slate-100" placeholder="e.g. Permitted Feed A" />
      </div>
      <div>
        <label class="block text-[11px] text-slate-400 mb-1">GMP (₹)</label>
        <input v-model.number="form.gmp_inr" type="number" step="0.5" required class="w-full px-2.5 py-1.5 rounded bg-slate-950 border border-slate-800 text-xs text-slate-100" />
      </div>
      <div>
        <label class="block text-[11px] text-slate-400 mb-1">Confidence</label>
        <select v-model="form.confidence" class="w-full px-2.5 py-1.5 rounded bg-slate-950 border border-slate-800 text-xs text-slate-100">
          <option value="low">Low</option>
          <option value="medium">Medium</option>
          <option value="high">High</option>
        </select>
      </div>
      <div>
        <label class="block text-[11px] text-slate-400 mb-1">Notes</label>
        <input v-model="form.notes" class="w-full px-2.5 py-1.5 rounded bg-slate-950 border border-slate-800 text-xs text-slate-100" placeholder="Optional context" />
      </div>
      <button type="submit" class="px-3 py-1.5 rounded bg-indigo-600 hover:bg-indigo-500 text-xs font-medium text-white">
        Record Observation
      </button>
    </form>

    <!-- Latest Per Source -->
    <div v-if="data?.summary?.latest_per_source?.length" class="rounded-lg border border-slate-800 bg-slate-900/40 overflow-x-auto">
      <table class="w-full text-left text-xs">
        <thead class="border-b border-slate-800 text-slate-400">
          <tr>
            <th class="px-4 py-3">Source</th>
            <th class="px-4 py-3">GMP (₹)</th>
            <th class="px-4 py-3">GMP %</th>
            <th class="px-4 py-3">Implied Price</th>
            <th class="px-4 py-3">Age (hrs)</th>
            <th class="px-4 py-3">Flags</th>
          </tr>
        </thead>
        <tbody class="divide-y divide-slate-800/60">
          <tr v-for="s in data.summary.latest_per_source" :key="s.source">
            <td class="px-4 py-3 font-medium text-slate-100">{{ s.source }}</td>
            <td class="px-4 py-3 text-slate-200">₹{{ s.gmp_inr }}</td>
            <td class="px-4 py-3 text-indigo-300">{{ s.gmp_pct != null ? `${s.gmp_pct}%` : '—' }}</td>
            <td class="px-4 py-3 text-slate-200">{{ s.implied_listing_price != null ? `₹${s.implied_listing_price}` : '—' }}</td>
            <td class="px-4 py-3 text-slate-400">{{ s.age_hours }}h</td>
            <td class="px-4 py-3 space-x-1">
              <span v-if="s.is_conflicting" class="px-1.5 py-0.5 rounded bg-rose-500/20 text-rose-300 text-[10px]">CONFLICT</span>
              <span v-if="s.is_stale" class="px-1.5 py-0.5 rounded bg-amber-500/20 text-amber-300 text-[10px]">STALE</span>
              <span v-if="!s.is_conflicting && !s.is_stale" class="px-1.5 py-0.5 rounded bg-emerald-500/20 text-emerald-300 text-[10px]">FRESH</span>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <p v-if="data?.summary?.disclaimer" class="text-[11px] text-slate-500">{{ data.summary.disclaimer }}</p>
  </div>
</template>
