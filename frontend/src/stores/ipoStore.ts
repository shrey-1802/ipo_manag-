import { defineStore } from 'pinia'
import axios from 'axios'

export interface IPORecord {
  id: number
  company_name: string
  symbol?: string | null
  sector?: string | null
  industry?: string | null
  issue_type: string
  status: string
  price_band_low?: number | null
  price_band_high?: number | null
  issue_price?: number | null
  lot_size?: number | null
  total_issue_size_cr?: number | null
  fresh_issue_cr?: number | null
  ofs_cr?: number | null
  open_date?: string | null
  close_date?: string | null
  allotment_date?: string | null
  listing_date?: string | null
  is_approved: boolean
  data_completeness_pct: number
}

export const useIpoStore = defineStore('ipo', {
  state: () => ({
    ipos: [] as IPORecord[],
    watchlistIds: [] as number[],
    loading: false,
    error: null as string | null,
  }),
  actions: {
    async fetchIpos(params?: { status?: string; q?: string; issue_type?: string }) {
      this.loading = true
      this.error = null
      try {
        const res = await axios.get<IPORecord[]>('/api/v1/ipos', { params })
        this.ipos = res.data
      } catch (err: any) {
        this.error = err?.response?.data?.error || 'Failed to load IPOs'
      } finally {
        this.loading = false
      }
    },
    async createIpo(payload: Partial<IPORecord>) {
      const res = await axios.post<IPORecord>('/api/v1/ipos', payload)
      this.ipos.unshift(res.data)
      return res.data
    },
    async approveIpo(id: number) {
      const res = await axios.post<IPORecord>(`/api/v1/ipos/${id}/approve`)
      const idx = this.ipos.findIndex((i) => i.id === id)
      if (idx !== -1) this.ipos[idx] = res.data
      return res.data
    },
    toggleWatchlist(id: number) {
      const idx = this.watchlistIds.indexOf(id)
      if (idx === -1) this.watchlistIds.push(id)
      else this.watchlistIds.splice(idx, 1)
    },
  },
})
