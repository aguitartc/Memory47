<template>
  <div class="space-y-6">
    <h1 class="text-2xl font-bold text-gray-950">Cerca Avançada</h1>
    <div class="bg-white shadow p-6 rounded-lg space-y-4">
      <div class="flex space-x-2">
        <input
          v-model="query"
          type="text"
          placeholder="Cercar objectes, ubicacions..."
          class="flex-1 border border-gray-300 rounded-md shadow-sm p-2"
        />
        <button
          @click="handleSearch"
          class="bg-indigo-600 text-white px-4 py-2 rounded-md font-medium hover:bg-indigo-700"
        >
          Cercar
        </button>
      </div>

      <div v-if="loading" class="text-center py-4 text-gray-500">
        Cercant...
      </div>

      <div v-else-if="results.length > 0" class="space-y-2">
        <h3 class="font-semibold text-gray-700">Resultats:</h3>
        <ul class="divide-y divide-gray-200">
          <li v-for="(item, idx) in results" :key="idx" class="py-3">
            <p class="font-medium text-indigo-600">{{ item.name || item.title }}</p>
            <p class="text-sm text-gray-500">{{ item.description || '' }}</p>
          </li>
        </ul>
      </div>
      <div v-else-if="searched" class="text-center py-4 text-gray-500">
        No s'han trobat resultats.
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { api } from '@/services/api'

const query = ref('')
const results = ref<any[]>([])
const loading = ref(false)
const searched = ref(false)

const handleSearch = async () => {
  if (!query.value) return
  loading.value = true
  searched.value = true
  try {
    const response = await api.get('/search/', { params: { q: query.value } })
    results.value = response.data.results || response.data
  } catch (err) {
    console.error(err)
    results.value = []
  } finally {
    loading.value = false
  }
}
</script>
