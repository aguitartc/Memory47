<template>
  <div class="min-h-screen bg-gray-100 flex flex-col">
    <header class="bg-white shadow">
      <div class="max-w-7xl mx-auto py-4 px-4 sm:px-6 lg:px-8 flex justify-between items-center">
        <h1 class="text-2xl font-bold text-gray-900">Memory47 - Panell Principal</h1>
        <div class="flex items-center space-x-4">
          <span v-if="authStore.user" class="text-sm text-gray-700">
            Hola, {{ authStore.user.username || 'Usuari' }}
          </span>
          <button
            @click="handleLogout"
            class="bg-red-600 text-white px-4 py-2 rounded-md text-sm font-medium hover:bg-red-700 focus:outline-none"
          >
            Tancar Sessió
          </button>
        </div>
      </div>
    </header>
    <main class="flex-1 max-w-7xl w-full mx-auto py-6 sm:px-6 lg:px-8">
      <div class="px-4 py-6 sm:px-0">
        <div class="border-4 border-dashed border-gray-200 rounded-lg h-96 p-6 flex flex-col justify-center items-center text-center">
          <h2 class="text-xl font-semibold text-gray-700 mb-2">Benvingut a Memory47</h2>
          <p class="text-gray-500 max-w-md">
            Sistema de gestió d'objectes i ubicacions jeràrquiques. Selecciona un espai de treball o comença a explorar l'inventari.
          </p>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup lang="ts">
import { onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()

onMounted(async () => {
  if (!authStore.user) {
    await authStore.fetchUser()
  }
})

const handleLogout = () => {
  authStore.logout()
  router.push({ name: 'Login' })
}
</script>
