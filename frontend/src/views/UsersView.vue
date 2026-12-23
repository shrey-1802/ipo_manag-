<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import axios from 'axios'

interface UserItem {
  id: number
  email: string
  full_name: string
  role: string
  is_active: boolean
}

const users = ref<UserItem[]>([])
const form = reactive({ email: '', full_name: '', role: 'analyst' })

const loadUsers = async () => {
  try {
    const res = await axios.get<UserItem[]>('/api/v1/users')
    users.value = res.data
  } catch {
    users.value = []
  }
}

const addUser = async () => {
  if (!form.email || !form.full_name) return
  await axios.post('/api/v1/users', form)
  form.email = ''
  form.full_name = ''
  await loadUsers()
}

onMounted(loadUsers)
</script>

<template>
  <div class="space-y-6">
    <form @submit.prevent="addUser" class="p-4 rounded-lg border border-slate-800 bg-slate-900/40 flex flex-wrap gap-3 items-end">
      <div>
        <label class="block text-xs text-slate-400 mb-1">Full Name</label>
        <input v-model="form.full_name" required class="px-3 py-1.5 rounded bg-slate-950 border border-slate-800 text-xs text-slate-100" />
      </div>
      <div>
        <label class="block text-xs text-slate-400 mb-1">Email</label>
        <input v-model="form.email" type="email" required class="px-3 py-1.5 rounded bg-slate-950 border border-slate-800 text-xs text-slate-100" />
      </div>
      <div>
        <label class="block text-xs text-slate-400 mb-1">Role</label>
        <select v-model="form.role" class="px-3 py-1.5 rounded bg-slate-950 border border-slate-800 text-xs text-slate-100">
          <option value="admin">Admin</option>
          <option value="analyst">Analyst</option>
          <option value="viewer">Viewer</option>
        </select>
      </div>
      <button type="submit" class="px-4 py-1.5 rounded bg-indigo-600 hover:bg-indigo-500 text-xs font-medium text-white">
        Add User
      </button>
    </form>

    <div class="rounded-lg border border-slate-800 bg-slate-900/40 overflow-x-auto">
      <table class="w-full text-left text-xs">
        <thead class="border-b border-slate-800 text-slate-400">
          <tr>
            <th class="px-4 py-3">Name</th>
            <th class="px-4 py-3">Email</th>
            <th class="px-4 py-3">Role</th>
            <th class="px-4 py-3">Status</th>
          </tr>
        </thead>
        <tbody class="divide-y divide-slate-800/60">
          <tr v-for="u in users" :key="u.id">
            <td class="px-4 py-3 text-slate-100">{{ u.full_name }}</td>
            <td class="px-4 py-3 text-slate-300">{{ u.email }}</td>
            <td class="px-4 py-3 uppercase text-indigo-300">{{ u.role }}</td>
            <td class="px-4 py-3 text-emerald-400">{{ u.is_active ? 'Active' : 'Inactive' }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>
