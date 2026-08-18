import { defineStore } from 'pinia'
import { ref } from 'vue'
import { api } from '@/services/api'

export interface EventItem {
  id: number
  title: string
  description?: string
  date: string
  event_type: string
  object?: number
  location?: number
}

export const useEventsStore = defineStore('events', () => {
  const events = ref<EventItem[]>([])
  const loading = ref(false)
  const error = ref<string | null>(null)

  async function fetchEvents(params?: Record<string, any>) {
    loading.value = true
    error.value = null
    try {
      const response = await api.get('/events/events/', { params })
      events.value = response.data.results || response.data
    } catch (err: any) {
      error.value = err.response?.data?.detail || 'Error loading events'
    } finally {
      loading.value = false
    }
  }

  async function createEvent(data: Partial<EventItem>) {
    loading.value = true
    error.value = null
    try {
      const response = await api.post('/events/events/', data)
      events.value.push(response.data)
      return response.data
    } catch (err: any) {
      error.value = err.response?.data?.detail || 'Error creating event'
      throw err
    } finally {
      loading.value = false
    }
  }

  return {
    events,
    loading,
    error,
    fetchEvents,
    createEvent,
  }
})
