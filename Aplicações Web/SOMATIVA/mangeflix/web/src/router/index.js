import { createRouter, createWebHistory } from 'vue-router'
import { auth } from '../stores/auth'
import LoginView from '../views/LoginView.vue'
import CadastroView from '../views/CadastroView.vue'
import FilmesView from '../views/FilmesView.vue'
import FavoritosView from '../views/FavoritosView.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', redirect: '/filmes' },
    { path: '/login', name: 'login', component: LoginView, meta: { guest: true } },
    { path: '/cadastro', name: 'cadastro', component: CadastroView, meta: { guest: true } },
    { path: '/filmes', name: 'filmes', component: FilmesView, meta: { auth: true } },
    { path: '/favoritos', name: 'favoritos', component: FavoritosView, meta: { auth: true } },
    { path: '/:pathMatch(.*)*', redirect: '/filmes' },
  ],
})

router.beforeEach((to) => {
  if (to.meta.auth && !auth.isLogged.value) return { name: 'login' }
  if (to.meta.guest && auth.isLogged.value) return { name: 'filmes' }
})

export default router
