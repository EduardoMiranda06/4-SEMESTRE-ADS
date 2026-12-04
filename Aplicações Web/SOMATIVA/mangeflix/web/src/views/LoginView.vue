<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { auth } from '../stores/auth'
import { errorMessage } from '../services/api'

const router = useRouter()
const username = ref('')
const password = ref('')
const erro = ref('')
const loading = ref(false)

async function entrar() {
  erro.value = ''
  if (!username.value.trim() || !password.value) {
    erro.value = 'Informe usuário (ou e-mail) e senha.'
    return
  }
  loading.value = true
  try {
    await auth.login(username.value.trim(), password.value)
    router.push({ name: 'filmes' })
  } catch (e) {
    erro.value = e.response?.status === 401 ? 'Usuário ou senha incorretos.' : errorMessage(e)
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <section class="auth">
    <h1 class="logo">Mange<span>Flix</span></h1>
    <p class="lead">Entre para ver o catálogo e guardar seus favoritos.</p>
    <form novalidate @submit.prevent="entrar">
      <label>Usuário ou e-mail
        <input v-model="username" autocomplete="username" required />
      </label>
      <label>Senha
        <input v-model="password" type="password" autocomplete="current-password" required />
      </label>
      <p v-if="erro" class="erro" role="alert">{{ erro }}</p>
      <button class="btn primary block" :disabled="loading">{{ loading ? 'Entrando...' : 'Entrar' }}</button>
    </form>
    <p class="alt">Ainda não tem conta? <RouterLink to="/cadastro">Criar conta</RouterLink></p>
  </section>
</template>
