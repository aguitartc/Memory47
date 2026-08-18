<template>
  <div class="space-y-6">
    <div class="flex justify-between items-center">
      <h1 class="text-2xl font-bold text-gray-900">Inventari</h1>
      <button
        @click="openCreateModal"
        class="bg-indigo-600 text-white px-4 py-2 rounded-md text-sm font-medium hover:bg-indigo-700"
      >
        Nou Objecte
      </button>
    </div>

    <div class="bg-white shadow overflow-hidden sm:rounded-md">
      <ul role="list" class="divide-y divide-gray-200">
        <li v-for="item in items" :key="item.id">
          <div class="px-4 py-4 sm:px-6 flex items-center justify-between">
            <div>
              <h3 class="text-lg font-medium text-indigo-600">{{ item.name }}</h3>
              <p class="text-sm text-gray-500">{{ item.description || 'Sense descripció' }}</p>
            </div>
            <div class="flex items-center space-x-4">
              <span class="px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800">
                Qt: {{ item.quantity }}
              </span>
            </div>
          </div>
        </li>
        <li v-if="items.length === 0" class="px-4 py-8 text-center text-gray-500">
          No hi ha objectes a l'inventari.
        </li>
      </ul>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { api } from '@/services/api'
import type { Item } from '@/types'

const items = ref<Item[]>([])

const fetchItems = async () => {
  try {
    const response = await api.get('/inventory/')
    items.value = response.data.results || response.data
  } catch (error) {
    console.error('Error fetching inventory items:', error)
  }
}

const openCreateModal = () => {
  const name = prompt('Nom del nou objecte:')
  if (name) {
    createItem(name)
  }
}

const createItem = async (name: string) => {
  try {
    await api.post('/inventory/', { name, quantity: 1, location: 1 })
    await fetchItems()
  } catch (error) {
    console.error('Error creating item:', error)
  }
}

onMounted(() => {
  fetchItems()
})
</script>
