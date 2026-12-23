<script setup lang="ts">
import { ref } from 'vue'
import { useRoute } from 'vue-router'
import {
  LayoutDashboard,
  Compass,
  Calendar,
  PlusCircle,
  Building2,
  BarChart3,
  Scale,
  TrendingUp,
  Target,
  Activity,
  History,
  FlaskConical,
  FileText,
  Bookmark,
  Bell,
  Cpu,
  Bot,
  Users,
  Settings,
  ShieldCheck,
  Sun,
  Moon,
  Menu,
} from 'lucide-vue-next'

const route = useRoute()
const sidebarOpen = ref(true)
const isDark = ref(true)

const toggleTheme = () => {
  isDark.value = !isDark.value
  document.documentElement.classList.toggle('dark', isDark.value)
  document.documentElement.classList.toggle('light', !isDark.value)
}

const navItems = [
  { to: '/', label: 'Dashboard', icon: LayoutDashboard },
  { to: '/explorer', label: 'IPO Explorer', icon: Compass },
  { to: '/calendar', label: 'IPO Calendar', icon: Calendar },
  { to: '/add-ipo', label: 'Add IPO', icon: PlusCircle },
  { to: '/research', label: 'Company Research', icon: Building2 },
  { to: '/financials', label: 'Financial Analysis', icon: BarChart3 },
  { to: '/valuation', label: 'Valuation Engine', icon: Scale },
  { to: '/gmp', label: 'GMP Intelligence', icon: TrendingUp },
  { to: '/prediction', label: 'Listing Prediction', icon: Target },
  { to: '/subscription', label: 'Subscription Tracker', icon: Activity },
  { to: '/historical', label: 'Historical IPOs', icon: History },
  { to: '/backtesting', label: 'Backtesting', icon: FlaskConical },
  { to: '/reports', label: 'Research Reports', icon: FileText },
  { to: '/watchlist', label: 'Watchlist', icon: Bookmark },
  { to: '/notifications', label: 'Notifications', icon: Bell },
  { to: '/monitoring', label: 'Model Monitoring', icon: Cpu },
  { to: '/automation', label: 'Automation Centre', icon: Bot },
  { to: '/users', label: 'User Management', icon: Users },
  { to: '/settings', label: 'Admin Settings', icon: Settings },
  { to: '/audit-logs', label: 'Audit Logs', icon: ShieldCheck },
]
</script>

<template>
  <div class="min-h-screen flex bg-slate-950 text-slate-100">
    <!-- Sidebar -->
    <aside
      :class="[
        'border-r border-slate-800/80 bg-slate-900/60 transition-all duration-200 flex flex-col',
        sidebarOpen ? 'w-64' : 'w-16',
      ]"
    >
      <div class="h-14 flex items-center justify-between px-4 border-b border-slate-800/80">
        <span v-if="sidebarOpen" class="font-bold tracking-wider text-sm text-indigo-400">
          IPO INTELLIGENCE
        </span>
        <button
          @click="sidebarOpen = !sidebarOpen"
          class="p-1.5 rounded-md hover:bg-slate-800 text-slate-400 hover:text-slate-100"
          aria-label="Toggle sidebar"
        >
          <Menu class="w-4 h-4" />
        </button>
      </div>

      <nav class="flex-1 overflow-y-auto py-3 px-2 space-y-0.5">
        <router-link
          v-for="item in navItems"
          :key="item.to"
          :to="item.to"
          class="flex items-center gap-3 px-2.5 py-2 rounded-md text-xs font-medium transition-colors"
          :class="
            route.path === item.to
              ? 'bg-indigo-500/15 text-indigo-300 border border-indigo-500/30'
              : 'text-slate-400 hover:text-slate-100 hover:bg-slate-800/60'
          "
        >
          <component :is="item.icon" class="w-4 h-4 shrink-0" />
          <span v-if="sidebarOpen" class="truncate">{{ item.label }}</span>
        </router-link>
      </nav>
    </aside>

    <!-- Main Content -->
    <div class="flex-1 flex flex-col min-w-0">
      <header class="h-14 border-b border-slate-800/80 bg-slate-900/40 px-6 flex items-center justify-between">
        <div>
          <h1 class="text-sm font-semibold text-slate-100">
            {{ (route.meta.title as string) || 'Dashboard' }}
          </h1>
          <p class="text-[11px] text-slate-400">Research. Analyse. Predict. Understand the Market.</p>
        </div>
        <button
          @click="toggleTheme"
          class="p-2 rounded-md border border-slate-800 hover:bg-slate-800 text-slate-300"
          aria-label="Toggle theme"
        >
          <Sun v-if="isDark" class="w-4 h-4" />
          <Moon v-else class="w-4 h-4" />
        </button>
      </header>

      <main class="flex-1 p-6 overflow-y-auto">
        <router-view />
      </main>
    </div>
  </div>
</template>
