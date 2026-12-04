import axios from 'axios'
import { auth } from '../stores/auth'
import router from '../router'

const baseURL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api'
const api = axios.create({ baseURL, timeout: 15000 })

api.interceptors.request.use((config) => {
  if (auth.state.access) config.headers.Authorization = `Bearer ${auth.state.access}`
  return config
})

// Se o access token expirar, tenta renovar uma vez com o refresh; senão volta ao login.
api.interceptors.response.use(
  (r) => r,
  async (error) => {
    const original = error.config
    const isAuthCall = original?.url?.includes('/login/') || original?.url?.includes('/token/')
    if (error.response?.status === 401 && !isAuthCall && !original._retry && auth.state.refresh) {
      original._retry = true
      try {
        const { data } = await axios.post(`${baseURL}/token/refresh/`, { refresh: auth.state.refresh })
        auth.setAccess(data.access)
        original.headers.Authorization = `Bearer ${data.access}`
        return api(original)
      } catch {
        /* cai no logout abaixo */
      }
    }
    if (error.response?.status === 401 && !isAuthCall) {
      auth.logout()
      router.push({ name: 'login' })
    }
    return Promise.reject(error)
  },
)

/** Converte qualquer erro do axios em uma frase para o usuário. */
export function errorMessage(err, fallback = 'Algo deu errado. Tente novamente.') {
  if (!err.response) return 'Não foi possível falar com o servidor. Verifique sua conexão.'
  const data = err.response.data
  if (typeof data?.detail === 'string') return data.detail
  if (data && typeof data === 'object') {
    const first = Object.values(data).flat()[0]
    if (typeof first === 'string') return first
  }
  return fallback
}

export default api
