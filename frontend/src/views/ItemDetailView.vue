<template>
  <div class="space-y-6">
    <div class="flex justify-between items-center">
      <h1 class="text-2xl font-bold text-gray-950">Detall de l'Objecte</h1>
      <router-link to="/inventory" class="text-indigo-600 hover:text-indigo-800 text-sm font-medium">
        &larr; Tornar a l'inventari
      </router-link>
    </div>

    <div v-if="inventoryStore.loading" class="text-center py-4 text-gray-500">
      Carregant objecte...
    </div>

    <div v-else-if="inventoryStore.error" class="bg-red-50 text-red-700 p-4 rounded-md">
      {{ inventoryStore.error }}
    </div>

    <div v-else-if="inventoryStore.currentItem" class="bg-white shadow overflow-hidden sm:rounded-lg p-6 space-y-4">
      <div class="border-b border-gray-200 pb-4">
        <h2 class="text-xl font-semibold text-gray-900">{{ inventoryStore.currentItem.name }}</h2>
        <p class="text-sm text-gray-500 mt-1">{{ inventoryStore.currentItem.description || 'Sense descripció' }}</p>
      </div>

      <div class="grid grid-cols-2 gap-4 text-sm">
        <div>
          <span class="font-medium text-gray-500">Quantitat:</span>
          <span class="ml-2 text-gray-900">{{ inventoryStore.currentItem.quantity }}</span>
        </div>
        <div>
          <span class="font-medium text-gray-500">Categoria:</span>
          <span class="ml-2 text-gray-900">{{ inventoryStore.currentItem.category || 'N/A' }}</span>
        </div>
        <div>
          <span class="font-medium text-gray-500">Número de sèrie:</span>
          <span class="ml-2 text-gray-900">{{ inventoryStore.currentItem.serial_number || 'N/A' }}</span>
        </div>
        <div>
          <span class="font-medium text-gray-500">Ubicació ID:</span>
          <span class="ml-2 text-gray-900">{{ inventoryStore.currentItem.location }}</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { useInventoryStore } from '@/stores/inventory'

const route = useRoute()
const inventoryStore = useInventoryStore()

onMounted(() => {
  const itemId = Number(route.params.id)
  if (itemId) {
    inventoryStore.fetchItem(itemId)
  }
})
</script>
