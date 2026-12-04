import { reactive } from 'vue'

export const toast = reactive({ message: '', kind: 'ok', timer: null })

export function notify(message, kind = 'ok') {
  clearTimeout(toast.timer)
  toast.message = message
  toast.kind = kind
  toast.timer = setTimeout(() => (toast.message = ''), 3500)
}
