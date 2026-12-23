<script setup lang="ts">
import { ref, onMounted } from 'vue'
import axios from 'axios'
import { useIpoStore } from '@/stores/ipoStore'
import { Download, FileUp } from 'lucide-vue-next'

const store = useIpoStore()
const selectedIpoId = ref<number | null>(null)
const report = ref<any>(null)
const parseResult = ref<any>(null)
const parseError = ref<string | null>(null)

const loadReport = async () => {
  if (!selectedIpoId.value) return
  const res = await axios.get(`/api/v1/reports/${selectedIpoId.value}`)
  report.value = res.data
}

const downloadMarkdown = () => {
  if (!selectedIpoId.value) return
  window.open(`/api/v1/reports/${selectedIpoId.value}?format=markdown`, '_blank')
}

const onFileUpload = async (ev: Event) => {
  const input = ev.target as HTMLInputElement
  const file = input.files?.[0]
  if (!file) return
  parseError.value = null
  parseResult.value = null
  const fd = new FormData()
  fd.append('file', file)
  try {
    const res = await axios.post('/api/v1/reports/documents/parse', fd)
    parseResult.value = res.data
  } catch (err: any) {
    parseError.value = err?.response?.data?.message || err?.response?.data?.error || 'PDF parsing failed.'
  }
}

onMounted(async () => {
  await store.fetchIpos()
  if (store.ipos.length > 0) {
    selectedIpoId.value = store.ipos[0].id
    await loadReport()
  }
})
</script>

<template>
  <div class="space-y-6">
    <div class="flex flex-wrap items-center justify-between gap-3">
      <div class="flex items-center gap-2">
        <label class="text-xs text-slate-400">Select IPO:</label>
        <select v-model="selectedIpoId" @change="loadReport" class="px-3 py-1.5 rounded bg-slate-900 border border-slate-800 text-xs text-slate-100">
          <option v-for="ipo in store.ipos" :key="ipo.id" :value="ipo.id">{{ ipo.company_name }}</option>
        </select>
      </div>
      <button
        v-if="report"
        @click="downloadMarkdown"
        class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded bg-indigo-600 hover:bg-indigo-500 text-xs font-medium text-white"
      >
        <Download class="w-3.5 h-3.5" /> Export Markdown Report
      </button>
    </div>

    <div v-if="report" class="p-5 rounded-lg border border-slate-800 bg-slate-900/40 space-y-4">
      <div class="flex items-center justify-between border-b border-slate-800 pb-3">
        <div>
          <h3 class="text-base font-semibold text-slate-100">{{ report.ipo.company_name }}</h3>
          <p class="text-xs text-slate-400">
            {{ report.ipo.issue_type }} · {{ report.ipo.status }} · Completeness: {{ report.ipo.data_completeness_pct }}%
          </p>
        </div>
        <div class="text-right">
          <p class="text-[11px] text-slate-400">Fundamental Score</p>
          <p class="text-lg font-bold text-indigo-400">
            {{ report.fundamental_score.score !== null ? `${report.fundamental_score.score}/100 (${report.fundamental_score.grade})` : 'N/A' }}
          </p>
        </div>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-3 gap-4 text-xs">
        <div class="p-3 rounded bg-slate-950/60 border border-slate-800">
          <p class="text-slate-400">GMP Status</p>
          <p class="mt-1 font-medium text-slate-100">{{ report.gmp.status }}</p>
          <p class="text-indigo-300">
            {{ report.gmp.stats ? `Median ₹${report.gmp.stats.median_inr} (${report.gmp.stats.median_gmp_pct}%)` : 'Not Available' }}
          </p>
        </div>
        <div class="p-3 rounded bg-slate-950/60 border border-slate-800">
          <p class="text-slate-400">Latest Subscription</p>
          <p class="mt-1 font-medium text-slate-100">
            {{ report.latest_subscription?.total_times != null ? `${report.latest_subscription.total_times}x` : 'Not Available' }}
          </p>
        </div>
        <div class="p-3 rounded bg-slate-950/60 border border-slate-800">
          <p class="text-slate-400">Latest Prediction ({{ report.prediction_run_count }} runs)</p>
          <p class="mt-1 font-medium text-slate-100">
            {{ report.latest_prediction ? `₹${report.latest_prediction.base_price} (${report.latest_prediction.stage})` : 'Not Available' }}
          </p>
        </div>
      </div>

      <p class="text-[11px] text-slate-500">{{ report.disclaimer }}</p>
    </div>

    <!-- RHP / DRHP Document Extraction -->
    <div class="p-5 rounded-lg border border-slate-800 bg-slate-900/40 space-y-3">
      <div class="flex items-center justify-between">
        <div>
          <h4 class="text-xs font-semibold uppercase tracking-wider text-slate-300">RHP / DRHP PDF Text Preview</h4>
          <p class="text-[11px] text-slate-400">Upload an official DRHP/RHP PDF to extract the first 3 pages using PyMuPDF.</p>
        </div>
        <label class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded border border-slate-700 hover:bg-slate-800 text-xs text-slate-200 cursor-pointer">
          <FileUp class="w-3.5 h-3.5" /> Upload PDF
          <input type="file" accept="application/pdf" class="hidden" @change="onFileUpload" />
        </label>
      </div>
      <div v-if="parseError" class="text-xs text-amber-300">{{ parseError }}</div>
      <pre v-if="parseResult?.preview" class="p-3 rounded bg-slate-950 border border-slate-800 text-[11px] text-slate-300 max-h-60 overflow-auto whitespace-pre-wrap">{{ parseResult.preview }}</pre>
    </div>
  </div>
</template>
