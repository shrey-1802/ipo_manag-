<script setup lang="ts">
import { ref, onMounted } from 'vue'
import axios from 'axios'
import { useIpoStore } from '@/stores/ipoStore'

const store = useIpoStore()
const selectedIpoId = ref<number | null>(null)
const peerPe = ref(25)
const result = ref<any>(null)

const runValuation = async () => {
  if (!selectedIpoId.value) return
  const res = await axios.get(`/api/v1/financials/${selectedIpoId.value}/valuation`, {
    params: { peer_pe: peerPe.value },
  })
  result.value = res.data
}

onMounted(async () => {
  await store.fetchIpos()
  if (store.ipos.length > 0) {
    selectedIpoId.value = store.ipos[0].id
    await runValuation()
  }
})
</script>

<template>
  <div class="space-y-6">
    <div class="flex flex-wrap items-center gap-4">
      <div class="flex items-center gap-2">
        <label class="text-xs text-slate-400">IPO:</label>
        <select v-model="selectedIpoId" @change="runValuation" class="px-3 py-1.5 rounded bg-slate-900 border border-slate-800 text-xs text-slate-100">
          <option v-for="ipo in store.ipos" :key="ipo.id" :value="ipo.id">{{ ipo.company_name }}</option>
        </select>
      </div>
      <div class="flex items-center gap-2">
        <label class="text-xs text-slate-400">Peer P/E:</label>
        <input v-model.number="peerPe" type="number" step="0.5" class="w-24 px-3 py-1.5 rounded bg-slate-900 border border-slate-800 text-xs text-slate-100" />
      </div>
      <button @click="runValuation" class="px-4 py-1.5 rounded bg-indigo-600 hover:bg-indigo-500 text-xs font-medium text-white">
        Recalculate
      </button>
    </div>

    <div v-if="result" class="grid grid-cols-1 md:grid-cols-2 gap-6">
      <!-- Fundamental Score -->
      <div class="p-5 rounded-lg border border-slate-800 bg-slate-900/40 space-y-3">
        <div class="flex items-center justify-between">
          <h3 class="text-sm font-semibold text-slate-100">Fundamental Quality Score</h3>
          <span class="text-lg font-bold text-indigo-400">
            {{ result.fundamental_score.score !== null ? `${result.fundamental_score.score} / 100 (${result.fundamental_score.grade})` : 'Not Available' }}
          </span>
        </div>
        <div v-if="result.fundamental_score.breakdown?.length" class="space-y-2 text-xs">
          <div v-for="b in result.fundamental_score.breakdown" :key="b.metric" class="flex justify-between text-slate-300">
            <span>{{ b.metric }} ({{ b.value }})</span>
            <span class="text-indigo-300">{{ b.points }} / {{ b.max }}</span>
          </div>
        </div>
        <p v-else class="text-xs text-slate-400">{{ result.fundamental_score.note }}</p>
      </div>

      <!-- Theoretical Valuation Scenarios -->
      <div class="p-5 rounded-lg border border-slate-800 bg-slate-900/40 space-y-3">
        <h3 class="text-sm font-semibold text-slate-100">Theoretical Listing Scenarios</h3>
        <div v-if="result.valuation.available" class="space-y-2 text-xs">
          <div class="flex justify-between text-slate-400">
            <span>Implied P/E: {{ result.valuation.implied_pe ?? 'N/A' }}</span>
            <span>Ref Price: ₹{{ result.valuation.issue_price_ref }}</span>
          </div>
          <div class="grid grid-cols-3 gap-3 pt-2">
            <div class="p-3 rounded bg-rose-500/10 border border-rose-500/20">
              <div class="text-[10px] text-rose-300 uppercase">Bearish</div>
              <div class="text-sm font-semibold text-slate-100">₹{{ result.valuation.scenarios.bearish.price }}</div>
              <div class="text-[11px] text-rose-400">{{ result.valuation.scenarios.bearish.gain_pct }}%</div>
            </div>
            <div class="p-3 rounded bg-indigo-500/10 border border-indigo-500/20">
              <div class="text-[10px] text-indigo-300 uppercase">Base</div>
              <div class="text-sm font-semibold text-slate-100">₹{{ result.valuation.scenarios.base.price }}</div>
              <div class="text-[11px] text-indigo-300">{{ result.valuation.scenarios.base.gain_pct }}%</div>
            </div>
            <div class="p-3 rounded bg-emerald-500/10 border border-emerald-500/20">
              <div class="text-[10px] text-emerald-300 uppercase">Bullish</div>
              <div class="text-sm font-semibold text-slate-100">₹{{ result.valuation.scenarios.bullish.price }}</div>
              <div class="text-[11px] text-emerald-400">{{ result.valuation.scenarios.bullish.gain_pct }}%</div>
            </div>
          </div>
          <p class="text-[11px] text-slate-500 pt-1">{{ result.valuation.disclaimer }}</p>
        </div>
        <p v-else class="text-xs text-slate-400">{{ result.valuation.note }}</p>
      </div>
    </div>
  </div>
</template>
