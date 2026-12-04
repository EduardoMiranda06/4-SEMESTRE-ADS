<script setup>
import Navbar from './components/Navbar.vue'
import { toast } from './stores/toast'
import { auth } from './stores/auth'
</script>

<template>
  <Navbar v-if="auth.isLogged.value" />
  <main><RouterView /></main>
  <div v-if="toast.message" class="toast" :class="toast.kind" role="status" aria-live="polite">
    {{ toast.message }}
  </div>
</template>
