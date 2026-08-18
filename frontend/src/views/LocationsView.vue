<template>
  <div class="space-y-6">
    <div class="flex justify-between items-center">
      <h1 class="text-2xl font-bold text-gray-900">Ubicacions</h1>
      <button
        @click="openCreateModal"
        class="bg-indigo-600 text-white px-4 py-2 rounded-md text-sm font-medium hover:bg-indigo-750"
      >
        Nova Ubicació
      </button>
    </div>

    <div v-if="locationsStore.loading" class="text-center py-4 text-gray-500">
      Carregant ubicacions...
    </div>

    <div v-else-if="locationsStore.error" class="bg-red-50 text-red-700 p-4 rounded-md">
      {{ locationsStore.error }}
    </div>

    <div v-else class="bg-white shadow overflow-hidden sm:rounded-md">
      <ul class="divide-y divide-gray-200">
        <li v-for="location in locationsStore.locations" :key="location.id" class="px-6 py-4 flex justify-between items-center hover:bg-gray-50">
          <div>
            <h3 class="text-lg font-medium text-indigo-600">{{ location.name }}</h3>
            <p class="text-sm text-gray-500">{{ location.description || 'Sense descripció' }}</p>
          </div>
          <div class="flex space-x-2">
            <button
              @click="deleteLocation(location.id)"
              class="text-red-600 hover:text-red-900 text-sm font-medium"
            >
              Eliminar
            </button>
          </div>
        </li>
        <li v-if="locationsStore.locations.length === 0" class="px-6 py-4 text-center text-gray-500">
          No hi ha ubicacions registrades.
        </li>
      </ul>
    </div>

    <!-- Simple Create Modal / Form Container -->
    <div v-if="showModal" class="fixed inset-0 bg-gray-500 bg-opacity-75 flex items-center justify-center">
      <div class="bg-white p-6 rounded-lg max-w-md w-full space-y-4">
        <h2 class="text-xl font-bold">Nova Ubicació</h2>
        <form @submit.prevent="handleCreate" class="space-y-4">
          <div>
            <label class="block text-sm font-medium text-gray-700">Nom</label>
            <input v-model="form.name" type="text" required class="mt-1 block w-full border border-gray-300 rounded-md shadow-sm p-2" />
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700">Descripció</label>
            <textarea v-model="form.description" class="mt-1 block w-full border border-gray-300 rounded-md shadow-sm p-2"></textarea>
          </div>
          <div class="flex justify-end space-x-2">
            <button type="button" @click="showModal = false" class="bg-gray-200 px-4 py-2 rounded-md text-sm">Cancel·lar</button>
            <button type="submit" class="bg-indigo-600 text-white px-4 py-2 rounded-md text-sm">Guardar</button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, reactive } from 'vue'
import { useLocationsStore } from '@/stores/locations'

const locationsStore = useLocationsStore()
const showModal = ref(false)
const form = reactive({
  name: '',
  description: '',
  workspace: 1, // Default workspace fallback or selector
})

onMounted(() => {
  locationsStore.fetchLocations()
})

const openCreateModal = () => {
  form.name = ''
  form.description = ''
  showModal.value = true
}

const handleCreate = async () => {
  try {
    await locationsStore.createLocation(form)
    showModal.value = false
    locationsStore.fetchLocations()
  } catch (err) {
    console.error(err)
  }
}

const deleteLocation = async (id: number) => {
  if (confirm('Estàs segur que vols eliminar aquesta ubicació?')) {
    await locationsStore.deleteLocation(id)
    locationsStore.fetchLocations()
  }
}
</script>
