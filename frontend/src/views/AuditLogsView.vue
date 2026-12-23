<script setup lang="ts">
import { ref, onMounted } from 'vue'
import axios from 'axios'

interface AuditItem {
  id: number
  action: string
  entity_type: string
  entity_id: number | null
  details: Record<string, any> | null
  created_at: string
}

const logs = ref<AuditItem[]>([])

onMounted(async () => {
  try {
    const res = await axios.get<AuditItem[]>('/api/v1/audit-logs')
    logs.value = res.data
  } catch {
    logs.value = []
  }
})
</script>

<template>
  <div class="rounded-lg border border-slate-800 bg-slate-900/40 overflow-x-auto">
    <table class="w-full text-left text-xs">
      <thead class="border-b border-slate-800 text-slate-400">
        <tr>
          <th class="px-4 py-3">Timestamp</th>
          <th class="px-4 py-3">Action</th>
          <th class="px-4 py-3">Entity</th>
          <th class="px-4 py-3">Details</th>
        </tr>
      </thead>
      <tbody class="divide-y divide-slate-800/60">
        <tr v-if="logs.length === 0">
          <td colspan="4" class="px-4 py-8 text-center text-slate-400">No audit logs recorded yet.</td>
        </tr>
        <tr v-for="l in logs" :key="l.id">
          <td class="px-4 py-3 text-slate-400">{{ new Date(l.created_at).toLocaleString() }}</td>
          <td class="px-4 py-3 font-medium text-indigo-300">{{ l.action }}</td>
          <td class="px-4 py-3 text-slate-300">{{ l.entity_type }} #{{ l.entity_id ?? '—' }}</td>
          <td class="px-4 py-3 text-slate-400 font-mono text-[11px]">{{ JSON.stringify(l.details) }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>
