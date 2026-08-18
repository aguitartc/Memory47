import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import AuthLayout from '@/layouts/AuthLayout.vue'
import DefaultLayout from '@/layouts/DefaultLayout.vue'
import LoginView from '@/views/LoginView.vue'
import DashboardView from '@/views/DashboardView.vue'
import WorkspacesView from '@/views/WorkspacesView.vue'
import InventoryView from '@/views/InventoryView.vue'
import LocationsView from '@/views/LocationsView.vue'
import ItemDetailView from '@/views/ItemDetailView.vue'
import QRScanView from '@/views/QRScanView.vue'
import SearchView from '@/views/SearchView.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/auth',
      component: AuthLayout,
      meta: { requiresGuest: true },
      children: [
        {
          path: 'login',
          name: 'Login',
          component: LoginView,
        },
      ],
    },
    {
      path: '/login',
      redirect: '/auth/login',
    },
    {
      path: '/',
      component: DefaultLayout,
      meta: { requiresAuth: true },
      children: [
        {
          path: '',
          name: 'Dashboard',
          component: DashboardView,
        },
        {
          path: 'workspaces',
          name: 'Workspaces',
          component: WorkspacesView,
        },
        {
          path: 'inventory',
          name: 'Inventory',
          component: InventoryView,
        },
        {
          path: 'inventory/:id',
          name: 'ItemDetail',
          component: ItemDetailView,
        },
        {
          path: 'locations',
          name: 'Locations',
          component: LocationsView,
        },
        {
          path: 'qr-scan',
          name: 'QRScan',
          component: QRScanView,
        },
        {
          path: 'search',
          name: 'Search',
          component: SearchView,
        },
      ],
    },
  ],
})

router.beforeEach((to, _from, next) => {
  const authStore = useAuthStore()

  if (to.meta.requiresAuth && !authStore.isAuthenticated) {
    next({ name: 'Login' })
  } else if (to.meta.requiresGuest && authStore.isAuthenticated) {
    next({ name: 'Dashboard' })
  } else {
    next()
  }
})

export default router
