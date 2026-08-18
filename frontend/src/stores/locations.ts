import { defineStore } from 'pinia'
import { ref } from 'vue'
import { api } from '@/services/api'
import type { Location } from '@/types'

export const useLocationsStore = defineStore('locations', () => {
  const locations = ref<Location[]>([])
  const currentLocation = ref<Location | null>(null)
  const loading = ref(false)
  const error = ref<string | null>(null)

  async function fetchLocations(workspaceId?: number) {
    loading.value = true
    error.value = null
    try {
      const params = workspaceId ? { workspace: workspaceId } : {}
      const response = await api.get('/locations/locations/', { params })
      locations.value = response.data.results || response.data
    } catch (err: any) {
      error.value = err.response?.data?.detail || 'Error loading locations'
    } finally {
      loading.value = false
    }
  }

  async function fetchLocation(id: number) {
    loading.value = true
    error.value = null
    try {
      const response = await api.get(`/locations/locations/${id}/`)
      currentLocation.value = response.data
      return response.data
    } catch (err: any) {
      error.value = err.response?.data?.detail || 'Error loading location details'
    } finally {
      loading.value = false
    }
  }

  async function createLocation(data: Partial<Location>) {
    loading.value = true
    error.value = null
    try {
      const response = await api.post('/locations/locations/', data)
      locations.value.push(response.data)
      return response.data
    } catch (err: any) {
      error.value = err.response?.data?.detail || 'Error creating location'
      throw err
    } finally {
      loading.value = false
    }
  }

  async function updateLocation(id: number, data: Partial<Location>) {
    loading.value = true
    error.value = null
    try {
      const response = await api.patch(`/locations/locations/${id}/`, data)
      const index = locations.value.findIndex(l => l.id === id)
      if (index !== -1) {
        locations.value[index] = response.data
      }
      if (currentLocation.value?.id === id) {
        currentLocation.value = response.data
      }
      return response.data
    } catch (err: any) {
      error.value = err.response?.data?.detail || 'Error updating location'
      throw err
    } finally {
      loading.value = false
    }
  }

  async function deleteLocation(id: number) {
    loading.value = true
    error.value = null
    try {
      await api.delete(`/locations/locations/${id}/`)
      locations.value = locations.value.filter(l => l.id !== id)
      if (currentLocation.value?.id === id) {
        currentLocation.value = null
      }
    } catch (err: any) {
      error.value = err.response?.data?.detail || 'Error deleting location'
      throw err
    } finally {
      loading.value = false
    }
  }

  return {
    locations,
    currentLocation,
    loading,
    error,
    fetchLocations,
    fetchLocation,
    createLocation,
    updateLocation,
    deleteLocation,
  }
})
