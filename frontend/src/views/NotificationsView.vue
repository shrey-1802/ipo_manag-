<script setup lang="ts">
import { ref, onMounted } from 'vue'
import axios from 'axios'
import { CheckCheck } from 'lucide-vue-next'

interface NotifItem {
  id: number
  category: string
  severity: string
  title: string
  message: string
  is_read: boolean
  created_at: string
}

const items = ref<NotifItem[]>([])

const load = async () => {
  try {
    const res = await axios.get<NotifItem[]>('/api/v1/notifications')
    items.value = res.data
  } catch {
    items.value = []
  }
}

const markRead = async (id: number) => {
  await axios.post(`/api/v1/notifications/${id}/read`)
  await load()
}

const markAllRead = async () => {
  await axios.post('/api/v1/notifications/read-all')
  await load()
}

onMounted(load)
</script>

<template>
  <div class="space-y-4">
    <div class="flex items-center justify-between">
      <p class="text-xs text-slate-400">Alerts for conflicting GMP sources, stale data, and automation runs.</p>
      <button
        v-if="items.some((i) => !i.is_read)"
        @click="markAllRead"
        class="inline-flex items-center gap-1 px-3 py-1.5 rounded bg-slate-800 hover:bg-slate-700 text-xs text-slate-200"
      >
        <CheckCheck class="w-3.5 h-3.5" /> Mark all read
      </button>
    </div>

    <div v-if="items.length === 0" class="p-6 rounded-lg border border-slate-800 bg-slate-900/40 text-xs text-slate-400">
      No notifications yet.
    </div>

    <div v-else class="space-y-2">
      <div
        v-for="n in items"
        :key="n.id"
        class="p-4 rounded-lg border flex items-start justify-between gap-4"
        :class="n.is_read ? 'border-slate-800 bg-slate-900/30 opacity-70' : 'border-indigo-500/30 bg-slate-900/70'"
      >
        <div class="space-y-1">
          <div class="flex items-center gap-2">
            <span
              class="px-1.5 py-0.5 rounded text-[10px] uppercase"
              :class="
                n.severity === 'critical'
                  ? 'bg-rose-500/20 text-rose-300'
                  : n.severity === 'warning'
                    ? 'bg-amber-500/20 text-amber-300'
                    : 'bg-slate-800 text-slate-300'
              "
            >
              {{ n.category }}
            </span>
            <span class="text-sm font-medium text-slate-100">{{ n.title }}</span>
          </div>
          <p class="text-xs text-slate-400">{{ n.message }}</p>
          <p class="text-[10px] text-slate-500">{{ new Date(n.created_at).toLocaleString() }}</p>
        </div>
        <button v-if="!n.is_read" @click="markRead(n.id)" class="text-xs text-indigo-400 hover:underline shrink-0">
          Mark read
        </button>
      </div>
    </div>
  </div>
</template>
