import { reactive, computed } from 'vue'
import api from '../services/api'

const KEY = 'mangeflix.session'

function load() {
  try {
    return JSON.parse(localStorage.getItem(KEY)) || {}
  } catch {
    return {}
  }
}

const state = reactive({ access: null, refresh: null, usuario: null, ...load() })

function persist() {
  localStorage.setItem(KEY, JSON.stringify({ access: state.access, refresh: state.refresh, usuario: state.usuario }))
}

export const auth = {
  state,
  isLogged: computed(() => !!state.access),

  async login(username, password) {
    const { data } = await api.post('/login/', { username, password })
    state.access = data.access
    state.refresh = data.refresh
    state.usuario = data.usuario
    persist()
  },

  async register({ username, email, password, password2 }) {
    await api.post('/cadastro/', { username, email, password, password2 })
  },

  setAccess(token) {
    state.access = token
    persist()
  },

  logout() {
    state.access = state.refresh = state.usuario = null
    localStorage.removeItem(KEY)
  },
}
