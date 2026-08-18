<template>
  <div class="space-y-6">
    <h1 class="text-2xl font-bold text-gray-950">Lectura de Codi QR</h1>
    <div class="bg-white shadow p-6 rounded-lg space-y-4 max-w-lg mx-auto text-center">
      <p class="text-gray-600">Introduïu o escanegeu el codi QR per resoldre l'objecte o ubicació:</p>
      <div class="space-y-2">
        <input
          v-model="qrCode"
          type="text"
          placeholder="Ex: QR-123456"
          class="block w-full border border-gray-300 rounded-md shadow-sm p-2 text-center text-lg"
        />
        <button
          @click="handleResolveQR"
          class="w-full bg-indigo-600 text-white py-2 rounded-md font-medium hover:bg-indigo-700"
        >
          Resoldre QR
        </button>
      </div>

      <div v-if="resolvedResult" class="mt-4 p-4 bg-gray-50 rounded-md text-left">
        <h3 class="font-bold text-indigo-600">Resultat:</h3>
        <pre class="text-xs mt-2 overflow-x-auto">{{ JSON.stringify(resolvedResult, null, 2) }}</pre>
      </div>

      <div v-if="error" class="text-red-600 text-sm mt-2">
        {{ error }}
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { api } from '@/services/api'

const qrCode = ref('')
const resolvedResult = ref<any>(null)
const error = ref<string | null>(null)

const handleResolveQR = async () => {
  if (!qrCode.value) return
  error.value = null
  resolvedResult.value = null
  try {
    const response = await api.get(`/qr_codes/resolve/`, { params: { code: qrCode.value } })
    resolvedResult.value = response.data
  } catch (err: any) {
    error.value = err.response?.data?.detail || 'No s\'ha pogut resoldre el codi QR.'
  }
}
</script>
