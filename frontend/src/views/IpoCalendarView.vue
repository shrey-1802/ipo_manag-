<script setup lang="ts">
import { computed, onMounted } from 'vue'
import { useIpoStore } from '@/stores/ipoStore'

const store = useIpoStore()
onMounted(() => store.fetchIpos())

const scheduledIpos = computed(() =>
  store.ipos.filter((i) => i.open_date || i.close_date || i.listing_date)
)
</script>

<template>
  <div class="space-y-4">
    <h2 class="text-base font-semibold text-slate-100">IPO Calendar</h2>
    <div v-if="scheduledIpos.length === 0" class="p-6 rounded-lg border border-slate-800 bg-slate-900/40 text-xs text-slate-400">
      No IPOs with scheduled dates yet.
    </div>
    <div v-else class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
      <div v-for="ipo in scheduledIpos" :key="ipo.id" class="p-4 rounded-lg border border-slate-800 bg-slate-900/40 space-y-2">
        <div class="flex items-center justify-between">
          <span class="font-semibold text-sm text-slate-100">{{ ipo.company_name }}</span>
          <span class="text-[10px] uppercase px-2 py-0.5 rounded bg-slate-800 text-slate-300">{{ ipo.status }}</span>
        </div>
        <div class="text-xs text-slate-400 space-y-1">
          <div>Open: <span class="text-slate-200">{{ ipo.open_date || 'TBD' }}</span></div>
          <div>Close: <span class="text-slate-200">{{ ipo.close_date || 'TBD' }}</span></div>
          <div>Listing: <span class="text-slate-200">{{ ipo.listing_date || 'TBD' }}</span></div>
        </div>
      </div>
    </div>
  </div>
</template>
