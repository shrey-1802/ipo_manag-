<script setup lang="ts">
import { reactive, ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useIpoStore } from '@/stores/ipoStore'

const router = useRouter()
const store = useIpoStore()

const form = reactive({
  company_name: '',
  symbol: '',
  sector: '',
  industry: '',
  issue_type: 'Mainboard',
  status: 'draft',
  price_band_low: null as number | null,
  price_band_high: null as number | null,
  lot_size: null as number | null,
  total_issue_size_cr: null as number | null,
  fresh_issue_cr: null as number | null,
  ofs_cr: null as number | null,
  open_date: '',
  close_date: '',
  allotment_date: '',
  listing_date: '',
})

const saving = ref(false)
const feedback = ref<{ type: 'success' | 'error'; message: string } | null>(null)

const completeness = computed(() => {
  const keys = [
    'company_name',
    'symbol',
    'sector',
    'industry',
    'price_band_low',
    'price_band_high',
    'lot_size',
    'total_issue_size_cr',
    'open_date',
    'close_date',
    'listing_date',
  ] as const
  const filled = keys.filter((k) => form[k] !== null && form[k] !== '').length
  return Math.round((filled / keys.length) * 100)
})

const submitForm = async (asDraft: boolean) => {
  saving.value = true
  feedback.value = null
  try {
    const payload: Record<string, any> = {
      ...form,
      status: asDraft ? 'draft' : 'upcoming',
      open_date: form.open_date || null,
      close_date: form.close_date || null,
      allotment_date: form.allotment_date || null,
      listing_date: form.listing_date || null,
    }
    const created = await store.createIpo(payload)
    feedback.value = { type: 'success', message: `Saved ${created.company_name} (${created.data_completeness_pct}% complete).` }
    setTimeout(() => router.push('/explorer'), 800)
  } catch (err: any) {
    feedback.value = { type: 'error', message: err?.response?.data?.error || 'Failed to save IPO' }
  } finally {
    saving.value = false
  }
}
</script>

<template>
  <div class="max-w-4xl space-y-6">
    <div class="flex items-center justify-between">
      <div>
        <h2 class="text-base font-semibold text-slate-100">Add / Stage New IPO</h2>
        <p class="text-xs text-slate-400">Save partial drafts or submit complete pre-open data for approval.</p>
      </div>
      <div class="text-right">
        <span class="text-xs text-slate-400">Data Completeness</span>
        <div class="text-sm font-semibold text-indigo-400">{{ completeness }}%</div>
      </div>
    </div>

    <div v-if="feedback" class="p-3 rounded-md text-xs border" :class="feedback.type === 'success' ? 'bg-emerald-500/10 border-emerald-500/30 text-emerald-300' : 'bg-rose-500/10 border-rose-500/30 text-rose-300'">
      {{ feedback.message }}
    </div>

    <form @submit.prevent="submitForm(false)" class="space-y-6">
      <!-- Section 1: Company Identity -->
      <section class="p-5 rounded-lg border border-slate-800 bg-slate-900/40 space-y-4">
        <h3 class="text-xs font-semibold uppercase tracking-wider text-slate-300">1. Company Identity</h3>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <label class="block text-xs text-slate-400 mb-1">Company Name <span class="text-rose-400">*</span></label>
            <input v-model="form.company_name" required class="w-full px-3 py-2 rounded-md bg-slate-950 border border-slate-800 text-sm text-slate-100" placeholder="e.g. Acme Tech India Ltd" />
          </div>
          <div>
            <label class="block text-xs text-slate-400 mb-1">Symbol (Optional)</label>
            <input v-model="form.symbol" class="w-full px-3 py-2 rounded-md bg-slate-950 border border-slate-800 text-sm text-slate-100" placeholder="e.g. ACMETECH" />
          </div>
          <div>
            <label class="block text-xs text-slate-400 mb-1">Sector</label>
            <input v-model="form.sector" class="w-full px-3 py-2 rounded-md bg-slate-950 border border-slate-800 text-sm text-slate-100" placeholder="e.g. Technology" />
          </div>
          <div>
            <label class="block text-xs text-slate-400 mb-1">Issue Type</label>
            <select v-model="form.issue_type" class="w-full px-3 py-2 rounded-md bg-slate-950 border border-slate-800 text-sm text-slate-100">
              <option value="Mainboard">Mainboard</option>
              <option value="SME">SME</option>
            </select>
          </div>
        </div>
      </section>

      <!-- Section 2: Issue Structure & Pricing -->
      <section class="p-5 rounded-lg border border-slate-800 bg-slate-900/40 space-y-4">
        <h3 class="text-xs font-semibold uppercase tracking-wider text-slate-300">2. Issue Structure & Pricing</h3>
        <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div>
            <label class="block text-xs text-slate-400 mb-1">Price Band Low (₹)</label>
            <input v-model.number="form.price_band_low" type="number" step="0.01" class="w-full px-3 py-2 rounded-md bg-slate-950 border border-slate-800 text-sm text-slate-100" />
          </div>
          <div>
            <label class="block text-xs text-slate-400 mb-1">Price Band High (₹)</label>
            <input v-model.number="form.price_band_high" type="number" step="0.01" class="w-full px-3 py-2 rounded-md bg-slate-950 border border-slate-800 text-sm text-slate-100" />
          </div>
          <div>
            <label class="block text-xs text-slate-400 mb-1">Lot Size (Shares)</label>
            <input v-model.number="form.lot_size" type="number" class="w-full px-3 py-2 rounded-md bg-slate-950 border border-slate-800 text-sm text-slate-100" />
          </div>
          <div>
            <label class="block text-xs text-slate-400 mb-1">Total Issue Size (₹ Cr)</label>
            <input v-model.number="form.total_issue_size_cr" type="number" step="0.01" class="w-full px-3 py-2 rounded-md bg-slate-950 border border-slate-800 text-sm text-slate-100" />
          </div>
          <div>
            <label class="block text-xs text-slate-400 mb-1">Fresh Issue (₹ Cr)</label>
            <input v-model.number="form.fresh_issue_cr" type="number" step="0.01" class="w-full px-3 py-2 rounded-md bg-slate-950 border border-slate-800 text-sm text-slate-100" />
          </div>
          <div>
            <label class="block text-xs text-slate-400 mb-1">OFS (₹ Cr)</label>
            <input v-model.number="form.ofs_cr" type="number" step="0.01" class="w-full px-3 py-2 rounded-md bg-slate-950 border border-slate-800 text-sm text-slate-100" />
          </div>
        </div>
      </section>

      <!-- Section 3: Key Dates -->
      <section class="p-5 rounded-lg border border-slate-800 bg-slate-900/40 space-y-4">
        <h3 class="text-xs font-semibold uppercase tracking-wider text-slate-300">3. Key Dates</h3>
        <div class="grid grid-cols-1 md:grid-cols-4 gap-4">
          <div>
            <label class="block text-xs text-slate-400 mb-1">Open Date</label>
            <input v-model="form.open_date" type="date" class="w-full px-3 py-2 rounded-md bg-slate-950 border border-slate-800 text-sm text-slate-100" />
          </div>
          <div>
            <label class="block text-xs text-slate-400 mb-1">Close Date</label>
            <input v-model="form.close_date" type="date" class="w-full px-3 py-2 rounded-md bg-slate-950 border border-slate-800 text-sm text-slate-100" />
          </div>
          <div>
            <label class="block text-xs text-slate-400 mb-1">Allotment Date</label>
            <input v-model="form.allotment_date" type="date" class="w-full px-3 py-2 rounded-md bg-slate-950 border border-slate-800 text-sm text-slate-100" />
          </div>
          <div>
            <label class="block text-xs text-slate-400 mb-1">Listing Date</label>
            <input v-model="form.listing_date" type="date" class="w-full px-3 py-2 rounded-md bg-slate-950 border border-slate-800 text-sm text-slate-100" />
          </div>
        </div>
      </section>

      <div class="flex items-center gap-3">
        <button type="button" :disabled="saving" @click="submitForm(true)" class="px-4 py-2 rounded-md border border-slate-700 text-xs font-medium text-slate-200 hover:bg-slate-800">
          Save as Draft
        </button>
        <button type="submit" :disabled="saving" class="px-4 py-2 rounded-md bg-indigo-600 hover:bg-indigo-500 text-xs font-medium text-white">
          {{ saving ? 'Saving...' : 'Save & Stage IPO' }}
        </button>
      </div>
    </form>
  </div>
</template>
