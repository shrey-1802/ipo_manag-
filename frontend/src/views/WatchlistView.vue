<script setup lang="ts">
import { computed, onMounted } from 'vue'
import { useIpoStore } from '@/stores/ipoStore'

const store = useIpoStore()
onMounted(() => store.fetchIpos())

const watched = computed(() => store.ipos.filter((i) => store.watchlistIds.includes(i.id)))
</script>

<template>
  <div class="space-y-4">
    <h2 class="text-base font-semibold text-slate-100">Watchlist</h2>
    <div v-if="watched.length === 0" class="p-6 rounded-lg border border-slate-800 bg-slate-900/40 text-xs text-slate-400">
      Your watchlist is empty. Bookmark IPOs from the IPO Explorer.
    </div>
    <div v-else class="grid grid-cols-1 md:grid-cols-2 gap-4">
      <div v-for="ipo in watched" :key="ipo.id" class="p-4 rounded-lg border border-slate-800 bg-slate-900/40 flex items-center justify-between">
        <div>
          <p class="text-sm font-semibold text-slate-100">{{ ipo.company_name }}</p>
          <p class="text-xs text-slate-400">{{ ipo.issue_type }} · {{ ipo.status }}</p>
        </div>
        <button @click="store.toggleWatchlist(ipo.id)" class="text-xs text-rose-400 hover:underline">Remove</button>
      </div>
    </div>
  </div>
</template>
