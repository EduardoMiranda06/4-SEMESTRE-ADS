<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { auth } from '../stores/auth'
import { errorMessage } from '../services/api'
import { notify } from '../stores/toast'

const router = useRouter()
const form = ref({ username: '', email: '', password: '', password2: '' })
const erro = ref('')
const loading = ref(false)

function validar() {
  const f = form.value
  if (!f.username.trim() || !f.email.trim() || !f.password || !f.password2) return 'Preencha todos os campos.'
  if (!/^\S+@\S+\.\S+$/.test(f.email)) return 'Informe um e-mail válido.'
  if (f.password.length < 8) return 'A senha precisa ter pelo menos 8 caracteres.'
  if (f.password !== f.password2) return 'As senhas não coincidem.'
  return ''
}

async function cadastrar() {
  erro.value = validar()
  if (erro.value) return
  loading.value = true
  try {
    await auth.register({ ...form.value, username: form.value.username.trim(), email: form.value.email.trim() })
    notify('Conta criada! Entre com seus dados.')
    router.push({ name: 'login' })
  } catch (e) {
    erro.value = errorMessage(e, 'Não foi possível criar a conta.')
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <section class="auth">
    <h1 class="logo">Mange<span>Flix</span></h1>
    <p class="lead">Crie sua conta em menos de um minuto.</p>
    <form novalidate @submit.prevent="cadastrar">
      <label>Nome de usuário <input v-model="form.username" autocomplete="username" required /></label>
      <label>E-mail <input v-model="form.email" type="email" autocomplete="email" required /></label>
      <label>Senha <input v-model="form.password" type="password" autocomplete="new-password" required /></label>
      <label>Confirmar senha <input v-model="form.password2" type="password" autocomplete="new-password" required /></label>
      <p v-if="erro" class="erro" role="alert">{{ erro }}</p>
      <button class="btn primary block" :disabled="loading">{{ loading ? 'Criando...' : 'Criar conta' }}</button>
    </form>
    <p class="alt">Já tem conta? <RouterLink to="/login">Fazer login</RouterLink></p>
  </section>
</template>
