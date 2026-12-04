<script setup>
import { computed, onMounted, ref } from 'vue'
import api, { errorMessage } from '../services/api'
import { notify } from '../stores/toast'
import FilmeCard from '../components/FilmeCard.vue'

const filmes = ref([])
const loading = ref(true)
const erro = ref('')
const busyId = ref(null)
const generoAtivo = ref('Todos')
const busca = ref('')

const generos = computed(() => ['Todos', ...new Set(filmes.value.map((f) => f.genero).filter(Boolean))])
const visiveis = computed(() =>
  filmes.value.filter(
    (f) =>
      (generoAtivo.value === 'Todos' || f.genero === generoAtivo.value) &&
      f.titulo.toLowerCase().includes(busca.value.trim().toLowerCase()),
  ),
)

async function carregar() {
  loading.value = true
  erro.value = ''
  try {
    filmes.value = (await api.get('/filmes/')).data
  } catch (e) {
    erro.value = errorMessage(e, 'Não foi possível carregar o catálogo.')
  } finally {
    loading.value = false
  }
}

async function alternarFavorito(filme) {
  busyId.value = filme.id
  try {
    if (filme.favoritado) {
      await api.delete(`/favoritos/${filme.favorito_id}/`)
      filme.favoritado = false
      filme.favorito_id = null
      notify(`“${filme.titulo}” saiu dos favoritos.`)
    } else {
      const { data } = await api.post('/favoritos/', { filme_id: filme.id })
      filme.favoritado = true
      filme.favorito_id = data.id
      notify(`“${filme.titulo}” foi para os favoritos.`)
    }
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
    <div class="page-head">
      <h1>Catálogo</h1>
      <input v-model="busca" class="search" type="search" placeholder="Buscar pelo título" aria-label="Buscar filme" />
    </div>
    <div v-if="!loading && !erro" class="chips" role="group" aria-label="Gêneros">
      <button v-for="g in generos" :key="g" class="chip" :class="{ on: g === generoAtivo }" @click="generoAtivo = g">{{ g }}</button>
    </div>

    <p v-if="loading" class="state">Carregando filmes...</p>
    <div v-else-if="erro" class="state">
      <p class="erro">{{ erro }}</p>
      <button class="btn primary" @click="carregar">Tentar de novo</button>
    </div>
    <p v-else-if="!visiveis.length" class="state">Nenhum filme encontrado com esses filtros.</p>
    <div v-else class="grid">
      <FilmeCard v-for="f in visiveis" :key="f.id" :filme="f" :busy="busyId === f.id" @toggle="alternarFavorito" />
    </div>
  </section>
</template>
