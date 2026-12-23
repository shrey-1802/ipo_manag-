import { createRouter, createWebHistory } from 'vue-router'
import DashboardView from '@/views/DashboardView.vue'
import IpoExplorerView from '@/views/IpoExplorerView.vue'
import IpoCalendarView from '@/views/IpoCalendarView.vue'
import AddIpoView from '@/views/AddIpoView.vue'
import WatchlistView from '@/views/WatchlistView.vue'
import UsersView from '@/views/UsersView.vue'
import AuditLogsView from '@/views/AuditLogsView.vue'
import FinancialAnalysisView from '@/views/FinancialAnalysisView.vue'
import ValuationEngineView from '@/views/ValuationEngineView.vue'
import GmpIntelligenceView from '@/views/GmpIntelligenceView.vue'
import SubscriptionTrackerView from '@/views/SubscriptionTrackerView.vue'
import NotificationsView from '@/views/NotificationsView.vue'
import AutomationView from '@/views/AutomationView.vue'
import ListingPredictionView from '@/views/ListingPredictionView.vue'
import HistoricalIposView from '@/views/HistoricalIposView.vue'
import BacktestingView from '@/views/BacktestingView.vue'
import ResearchReportsView from '@/views/ResearchReportsView.vue'
import PlaceholderView from '@/views/PlaceholderView.vue'

const navRoutes = [
  { path: '/', name: 'dashboard', title: 'Dashboard', component: DashboardView },
  { path: '/explorer', name: 'explorer', title: 'IPO Explorer', component: IpoExplorerView },
  { path: '/calendar', name: 'calendar', title: 'IPO Calendar', component: IpoCalendarView },
  { path: '/add-ipo', name: 'add-ipo', title: 'Add IPO', component: AddIpoView },
  { path: '/research', name: 'research', title: 'Company Research', component: ResearchReportsView },
  { path: '/financials', name: 'financials', title: 'Financial Analysis', component: FinancialAnalysisView },
  { path: '/valuation', name: 'valuation', title: 'Valuation Engine', component: ValuationEngineView },
  { path: '/gmp', name: 'gmp', title: 'GMP Intelligence', component: GmpIntelligenceView },
  { path: '/prediction', name: 'prediction', title: 'Listing Prediction', component: ListingPredictionView },
  { path: '/subscription', name: 'subscription', title: 'Subscription Tracker', component: SubscriptionTrackerView },
  { path: '/historical', name: 'historical', title: 'Historical IPOs', component: HistoricalIposView },
  { path: '/backtesting', name: 'backtesting', title: 'Backtesting', component: BacktestingView },
  { path: '/reports', name: 'reports', title: 'Research Reports', component: ResearchReportsView },
  { path: '/watchlist', name: 'watchlist', title: 'Watchlist', component: WatchlistView },
  { path: '/notifications', name: 'notifications', title: 'Notifications', component: NotificationsView },
  { path: '/monitoring', name: 'monitoring', title: 'Model Monitoring', component: BacktestingView },
  { path: '/automation', name: 'automation', title: 'Automation Control Centre', component: AutomationView },
  { path: '/users', name: 'users', title: 'User Management', component: UsersView },
  { path: '/settings', name: 'settings', title: 'Admin Settings', component: PlaceholderView },
  { path: '/audit-logs', name: 'audit-logs', title: 'Audit Logs', component: AuditLogsView },
]

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: navRoutes.map((r) => ({
    path: r.path,
    name: r.name,
    component: r.component,
    meta: { title: r.title },
  })),
})

export default router
