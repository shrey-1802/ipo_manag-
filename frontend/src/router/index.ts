import { createRouter, createWebHistory } from 'vue-router'
import DashboardView from '@/views/DashboardView.vue'
import PlaceholderView from '@/views/PlaceholderView.vue'

const navRoutes = [
  { path: '/', name: 'dashboard', title: 'Dashboard', component: DashboardView },
  { path: '/explorer', name: 'explorer', title: 'IPO Explorer', component: PlaceholderView },
  { path: '/calendar', name: 'calendar', title: 'IPO Calendar', component: PlaceholderView },
  { path: '/add-ipo', name: 'add-ipo', title: 'Add IPO', component: PlaceholderView },
  { path: '/research', name: 'research', title: 'Company Research', component: PlaceholderView },
  { path: '/financials', name: 'financials', title: 'Financial Analysis', component: PlaceholderView },
  { path: '/valuation', name: 'valuation', title: 'Valuation Engine', component: PlaceholderView },
  { path: '/gmp', name: 'gmp', title: 'GMP Intelligence', component: PlaceholderView },
  { path: '/prediction', name: 'prediction', title: 'Listing Prediction', component: PlaceholderView },
  { path: '/subscription', name: 'subscription', title: 'Subscription Tracker', component: PlaceholderView },
  { path: '/historical', name: 'historical', title: 'Historical IPOs', component: PlaceholderView },
  { path: '/backtesting', name: 'backtesting', title: 'Backtesting', component: PlaceholderView },
  { path: '/reports', name: 'reports', title: 'Research Reports', component: PlaceholderView },
  { path: '/watchlist', name: 'watchlist', title: 'Watchlist', component: PlaceholderView },
  { path: '/notifications', name: 'notifications', title: 'Notifications', component: PlaceholderView },
  { path: '/monitoring', name: 'monitoring', title: 'Model Monitoring', component: PlaceholderView },
  { path: '/automation', name: 'automation', title: 'Automation Control Centre', component: PlaceholderView },
  { path: '/users', name: 'users', title: 'User Management', component: PlaceholderView },
  { path: '/settings', name: 'settings', title: 'Admin Settings', component: PlaceholderView },
  { path: '/audit-logs', name: 'audit-logs', title: 'Audit Logs', component: PlaceholderView },
]

const router = createRouter({
  history: createWebHistory(),
  routes: navRoutes.map((r) => ({
    path: r.path,
    name: r.name,
    component: r.component,
    meta: { title: r.title },
  })),
})

export default router
