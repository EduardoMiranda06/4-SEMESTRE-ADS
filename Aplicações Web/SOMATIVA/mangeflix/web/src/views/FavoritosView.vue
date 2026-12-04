<script setup>
import { onMounted, ref } from 'vue'
import api, { errorMessage } from '../services/api'
import { notify } from '../stores/toast'
import FilmeCard from '../components/FilmeCard.vue'

const favoritos = ref([])
const loading = ref(true)
const erro = ref('')
const busyId = ref(null)

async function carregar() {
  loading.value = true
  erro.value = ''
  try {
    favoritos.value = (await api.get('/favoritos/')).data
  } catch (e) {
    erro.value = errorMessage(e, 'Não foi possível carregar seus favoritos.')
  } finally {
    loading.value = false
  }
}

async function remover(filme) {
  const fav = favoritos.value.find((f) => f.filme.id === filme.id)
  busyId.value = filme.id
  try {
    await api.delete(`/favoritos/${fav.id}/`)
    favoritos.value = favoritos.value.filter((f) => f.id !== fav.id)
    notify(`“${filme.titulo}” saiu dos favoritos.`)
  } catch (e) {
    notify(errorMessage(e), 'err')
  } finally {
    busyId.value = null
  }
}

onMounted(carregar)
</script>

<template>
  <section class="page">
    <div class="page-head"><h1>Meus favoritos</h1></div>
    <p v-if="loading" class="state">Carregando seus favoritos...</p>
    <div v-else-if="erro" class="state">
      <p class="erro">{{ erro }}</p>
      <button class="btn primary" @click="carregar">Tentar de novo</button>
    </div>
    <div v-else-if="!favoritos.length" class="state">
      <p>Você ainda não tem filmes favoritos.</p>
      <RouterLink to="/filmes" class="btn primary">Explorar o catálogo</RouterLink>
    </div>
    <div v-else class="grid tickets">
      <FilmeCard v-for="f in favoritos" :key="f.id" :filme="{ ...f.filme, favoritado: true }" compact :busy="busyId === f.filme.id" @toggle="remover" />
    </div>
  </section>
</template>
