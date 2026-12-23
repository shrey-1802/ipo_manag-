<script setup lang="ts">
import { ref, onMounted } from 'vue'
import axios from 'axios'
import { Play, Power } from 'lucide-vue-next'

interface JobItem {
  id: number
  job_name: string
  job_type: string
  schedule_cron: string | null
  is_enabled: boolean
  last_status: string
  last_run_at: string | null
  records_processed: number
}

const jobs = ref<JobItem[]>([])
const runningId = ref<number | null>(null)

const loadJobs = async () => {
  try {
    const res = await axios.get<JobItem[]>('/api/v1/automation/jobs')
    jobs.value = res.data
  } catch {
    jobs.value = []
  }
}

const toggleJob = async (id: number) => {
  await axios.post(`/api/v1/automation/jobs/${id}/toggle`)
  await loadJobs()
}

const runJob = async (id: number) => {
  runningId.value = id
  try {
    await axios.post(`/api/v1/automation/jobs/${id}/run`)
    await loadJobs()
  } finally {
    runningId.value = null
  }
}

onMounted(loadJobs)
</script>

<template>
  <div class="space-y-4">
    <p class="text-xs text-slate-400">
      Manage Celery/Beat collection jobs and staleness monitors. External feeds run only for permitted, configured sources.
    </p>

    <div class="rounded-lg border border-slate-800 bg-slate-900/40 overflow-x-auto">
      <table class="w-full text-left text-xs">
        <thead class="border-b border-slate-800 text-slate-400">
          <tr>
            <th class="px-4 py-3">Job Name</th>
            <th class="px-4 py-3">Schedule</th>
            <th class="px-4 py-3">Status</th>
            <th class="px-4 py-3">Last Run</th>
            <th class="px-4 py-3">Processed</th>
            <th class="px-4 py-3 text-right">Controls</th>
          </tr>
        </thead>
        <tbody class="divide-y divide-slate-800/60">
          <tr v-if="jobs.length === 0">
            <td colspan="6" class="px-4 py-8 text-center text-slate-400">No automation jobs available (start Flask API to initialize defaults).</td>
          </tr>
          <tr v-for="j in jobs" :key="j.id">
            <td class="px-4 py-3 font-medium text-slate-100">
              {{ j.job_name }}
              <span v-if="!j.is_enabled" class="ml-2 text-[10px] px-1.5 py-0.5 rounded bg-slate-800 text-slate-400">PAUSED</span>
            </td>
            <td class="px-4 py-3 font-mono text-[11px] text-slate-400">{{ j.schedule_cron || 'Manual' }}</td>
            <td class="px-4 py-3">
              <span
                class="px-2 py-0.5 rounded-full text-[10px] uppercase"
                :class="
                  j.last_status === 'success'
                    ? 'bg-emerald-500/15 text-emerald-300'
                    : j.last_status === 'failed'
                      ? 'bg-rose-500/15 text-rose-300'
                      : 'bg-slate-800 text-slate-300'
                "
              >
                {{ j.last_status }}
              </span>
            </td>
            <td class="px-4 py-3 text-slate-400">{{ j.last_run_at ? new Date(j.last_run_at).toLocaleString() : 'Never' }}</td>
            <td class="px-4 py-3 text-slate-300">{{ j.records_processed }}</td>
            <td class="px-4 py-3 text-right space-x-2">
              <button
                @click="toggleJob(j.id)"
                class="inline-flex items-center gap-1 px-2 py-1 rounded border border-slate-700 hover:bg-slate-800 text-slate-300"
              >
                <Power class="w-3 h-3" /> {{ j.is_enabled ? 'Disable' : 'Enable' }}
              </button>
              <button
                @click="runJob(j.id)"
                :disabled="runningId === j.id"
                class="inline-flex items-center gap-1 px-2 py-1 rounded bg-indigo-600 hover:bg-indigo-500 text-white disabled:opacity-50"
              >
                <Play class="w-3 h-3" /> {{ runningId === j.id ? 'Running...' : 'Run Now' }}
              </button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>
