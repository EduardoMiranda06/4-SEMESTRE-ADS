<script setup>
import { ref } from 'vue'

defineProps({
  filme: { type: Object, required: true },
  busy: Boolean,
  compact: Boolean,
})
defineEmits(['toggle'])

const semImagem = ref(false)
</script>

<template>
  <article class="card" :class="{ fav: filme.favoritado, compact }">
    <div class="poster">
      <img v-if="filme.imagem && !semImagem" :src="filme.imagem" :alt="`Pôster de ${filme.titulo}`" loading="lazy" referrerpolicy="no-referrer" @error="semImagem = true" />
      <div v-else class="poster-fallback">{{ filme.titulo }}</div>
      <span v-if="filme.favoritado" class="ribbon">Favorito</span>
    </div>
    <div class="info">
      <h3>{{ filme.titulo }}</h3>
      <p class="meta">
        <span v-if="filme.genero">{{ filme.genero }}, </span>{{ filme.ano_lancamento }}
        <span v-if="filme.duracao">, {{ filme.duracao }}</span>
      </p>
      <p v-if="!compact && filme.sinopse" class="sinopse">{{ filme.sinopse }}</p>
      <p class="nota" :aria-label="`Nota ${filme.nota}`">★ {{ Number(filme.nota).toFixed(1) }}</p>
      <button class="btn" :class="filme.favoritado ? 'ghost' : 'primary'" :disabled="busy" :aria-pressed="filme.favoritado" @click="$emit('toggle', filme)">
        {{ filme.favoritado ? 'Remover dos favoritos' : 'Adicionar aos favoritos' }}
      </button>
    </div>
  </article>
</template>
