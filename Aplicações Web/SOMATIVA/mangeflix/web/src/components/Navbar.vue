<script setup>
import { useRouter } from 'vue-router'
import { auth } from '../stores/auth'

const router = useRouter()
function sair() {
  auth.logout()
  router.push({ name: 'login' })
}
</script>

<template>
  <header class="navbar">
    <RouterLink to="/filmes" class="brand">Mange<span>Flix</span></RouterLink>
    <nav aria-label="Principal">
      <RouterLink to="/filmes">Catálogo</RouterLink>
      <RouterLink to="/favoritos">Meus favoritos</RouterLink>
    </nav>
    <div class="user">
      <span class="hello">{{ auth.state.usuario?.username }}</span>
      <button class="btn ghost" @click="sair">Sair</button>
    </div>
  </header>
</template>
