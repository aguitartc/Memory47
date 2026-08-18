import { defineStore } from 'pinia'
import { ref } from 'vue'
import { api } from '@/services/api'
import type { Item } from '@/types'

export const useInventoryStore = defineStore('inventory', () => {
  const items = ref<Item[]>([])
  const currentItem = ref<Item | null>(null)
  const loading = ref(false)
  const error = ref<string | null>(null)

  async function fetchItems(workspaceId?: number) {
    loading.value = true
    error.value = null
    try {
      const params = workspaceId ? { workspace: workspaceId } : {}
      const response = await api.get('/inventory/items/', { params })
      items.value = response.data.results || response.data
    } catch (err: any) {
      error.value = err.response?.data?.detail || 'Error loading items'
    } finally {
      loading.value = false
    }
  }

  async function fetchItem(id: number) {
    loading.value = true
    error.value = null
    try {
      const response = await api.get(`/inventory/items/${id}/`)
      currentItem.value = response.data
      return response.data
    } catch (err: any) {
      error.value = err.response?.data?.detail || 'Error loading item details'
    } finally {
      loading.value = false
    }
  }

  async function createItem(data: Partial<Item>) {
    loading.value = true
    error.value = null
    try {
      const response = await api.post('/inventory/items/', data)
      items.value.push(response.data)
      return response.data
    } catch (err: any) {
      error.value = err.response?.data?.detail || 'Error creating item'
      throw err
    } finally {
      loading.value = false
    }
  }

  async function updateItem(id: number, data: Partial<Item>) {
    loading.value = true
    error.value = null
    try {
      const response = await api.patch(`/inventory/items/${id}/`, data)
      const index = items.value.findIndex(i => i.id === id)
      if (index !== -1) {
        items.value[index] = response.data
      }
      if (currentItem.value?.id === id) {
        currentItem.value = response.data
      }
      return response.data
    } catch (err: any) {
      error.value = err.response?.data?.detail || 'Error updating item'
      throw err
    } finally {
      loading.value = false
    }
  }

  async function deleteItem(id: number) {
    loading.value = true
    error.value = null
    try {
      await api.delete(`/inventory/items/${id}/`)
      items.value = items.value.filter(i => i.id !== id)
      if (currentItem.value?.id === id) {
        currentItem.value = null
      }
    } catch (err: any) {
      error.value = err.response?.data?.detail || 'Error deleting item'
      throw err
    } finally {
      loading.value = false
    }
  }

  return {
    items,
    currentItem,
    loading,
    error,
    fetchItems,
    fetchItem,
    createItem,
    updateItem,
    deleteItem,
  }
})
