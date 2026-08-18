export interface User {
  id: number
  username: string
  email: string
  first_name?: string
  last_name?: string
}

export interface Workspace {
  id: number
  name: string
  description?: string
  owner: User
  created_at: string
}

export interface Location {
  id: number
  name: string
  workspace: number
  parent?: number | null
  description?: string
  qr_code?: string
}

export interface Item {
  id: number
  name: string
  description?: string
  location: number
  quantity: number
  category?: string
  serial_number?: string
  qr_code?: string
}
