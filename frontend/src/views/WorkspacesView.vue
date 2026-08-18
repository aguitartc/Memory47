<template>
  <div class="space-y-6">
    <div class="flex justify-between items-center">
      <h1 class="text-2xl font-bold text-gray-900">Espais de Treball (Workspaces)</h1>
      <button
        @click="openCreateModal"
        class="bg-indigo-600 text-white px-4 py-2 rounded-md text-sm font-medium hover:bg-indigo-700"
      >
        Nou Espai de Treball
      </button>
    </div>

    <div class="bg-white shadow overflow-hidden sm:rounded-md">
      <ul role="list" class="divide-y divide-gray-200">
        <li v-for="workspace in workspaces" :key="workspace.id">
          <div class="px-4 py-4 sm:px-6 flex items-center justify-between">
            <div>
              <h3 class="text-lg font-medium text-indigo-600">{{ workspace.name }}</h3>
              <p class="text-sm text-gray-500">{{ workspace.description || 'Sense descripció' }}</p>
            </div>
            <div>
              <span class="text-xs text-gray-400">Creat per: {{ workspace.owner?.username || 'Usuari' }}</span>
            </div>
          </div>
        </li>
        <li v-if="workspaces.length === 0" class="px-4 py-8 text-center text-gray-500">
          No hi ha espais de treball creats.
        </li>
      </ul>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { api } from '@/services/api'
import type { Workspace } from '@/types'

const workspaces = ref<Workspace[]>([])

const fetchWorkspaces = async () => {
  try {
    const response = await api.get('/workspaces/')
    workspaces.value = response.data.results || response.data
  } catch (error) {
    console.error('Error fetching workspaces:', error)
  }
}

const openCreateModal = () => {
  const name = prompt('Nom del nou espai de treball:')
  if (name) {
    createWorkspace(name)
  }
}

const createWorkspace = async (name: string) => {
  try {
    await api.post('/workspaces/', { name })
    await fetchWorkspaces()
  } catch (error) {
    console.error('Error creating workspace:', error)
  }
}

onMounted(() => {
  fetchWorkspaces()
})
</script>
