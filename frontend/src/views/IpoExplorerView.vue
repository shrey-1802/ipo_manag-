<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useIpoStore } from '@/stores/ipoStore'
import { Bookmark, CheckCircle2 } from 'lucide-vue-next'

const store = useIpoStore()
const search = ref('')
const statusFilter = ref('')

const load = () => {
  store.fetchIpos({
    q: search.value || undefined,
    status: statusFilter.value || undefined,
  })
}

onMounted(load)
</script>

<template>
  <div class="space-y-4">
    <div class="flex flex-wrap items-center justify-between gap-3">
      <div class="flex items-center gap-2">
        <input
          v-model="search"
          @input="load"
          placeholder="Search company..."
          class="px-3 py-1.5 rounded-md bg-slate-900 border border-slate-800 text-xs text-slate-100 w-64"
        />
        <select v-model="statusFilter" @change="load" class="px-3 py-1.5 rounded-md bg-slate-900 border border-slate-800 text-xs text-slate-100">
          <option value="">All Statuses</option>
          <option value="draft">Draft</option>
          <option value="upcoming">Upcoming</option>
          <option value="open">Open</option>
          <option value="closed">Closed</option>
          <option value="listed">Listed</option>
        </select>
      </div>
      <router-link to="/add-ipo" class="px-3 py-1.5 rounded-md bg-indigo-600 hover:bg-indigo-500 text-xs font-medium text-white">
        + Add IPO
      </router-link>
    </div>

    <div class="rounded-lg border border-slate-800 bg-slate-900/40 overflow-x-auto">
      <table class="w-full text-left text-xs">
        <thead class="border-b border-slate-800 text-slate-400">
          <tr>
            <th class="px-4 py-3">Company</th>
            <th class="px-4 py-3">Type</th>
            <th class="px-4 py-3">Status</th>
            <th class="px-4 py-3">Price Band (₹)</th>
            <th class="px-4 py-3">Issue Size (Cr)</th>
            <th class="px-4 py-3">Completeness</th>
            <th class="px-4 py-3 text-right">Actions</th>
          </tr>
        </thead>
        <tbody class="divide-y divide-slate-800/60">
          <tr v-if="store.loading">
            <td colspan="7" class="px-4 py-8 text-center text-slate-400">Loading IPOs...</td>
          </tr>
          <tr v-else-if="store.ipos.length === 0">
            <td colspan="7" class="px-4 py-8 text-center text-slate-400">No IPOs found. Add one to get started.</td>
          </tr>
          <tr v-for="ipo in store.ipos" :key="ipo.id" class="hover:bg-slate-800/30">
            <td class="px-4 py-3 font-medium text-slate-100">
              {{ ipo.company_name }}
              <span v-if="ipo.symbol" class="ml-1 text-[10px] text-slate-400">({{ ipo.symbol }})</span>
            </td>
            <td class="px-4 py-3 text-slate-300">{{ ipo.issue_type }}</td>
            <td class="px-4 py-3">
              <span class="px-2 py-0.5 rounded-full text-[10px] uppercase bg-slate-800 text-slate-300">{{ ipo.status }}</span>
            </td>
            <td class="px-4 py-3 text-slate-300">
              {{ ipo.price_band_low && ipo.price_band_high ? `${ipo.price_band_low} - ${ipo.price_band_high}` : '—' }}
            </td>
            <td class="px-4 py-3 text-slate-300">{{ ipo.total_issue_size_cr ?? '—' }}</td>
            <td class="px-4 py-3 text-indigo-400">{{ ipo.data_completeness_pct }}%</td>
            <td class="px-4 py-3 text-right space-x-2">
              <button
                v-if="!ipo.is_approved"
                @click="store.approveIpo(ipo.id)"
                class="inline-flex items-center gap-1 px-2 py-1 rounded bg-emerald-500/15 text-emerald-300 hover:bg-emerald-500/25"
                title="Approve IPO"
              >
                <CheckCircle2 class="w-3.5 h-3.5" /> Approve
              </button>
              <button
                @click="store.toggleWatchlist(ipo.id)"
                class="p-1 rounded hover:bg-slate-800"
                :class="store.watchlistIds.includes(ipo.id) ? 'text-amber-400' : 'text-slate-400'"
                title="Toggle Watchlist"
              >
                <Bookmark class="w-3.5 h-3.5" />
              </button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>
