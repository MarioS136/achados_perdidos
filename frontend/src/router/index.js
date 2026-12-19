import { createRouter, createWebHistory } from 'vue-router'

import Login from '../views/Login.vue'
import Register from '../views/Register.vue'
import Dashboard from '../views/Dashboard.vue'
import CreateItem from '../views/CreateItem.vue'
import Items from '../views/Items.vue'


const routes = [
  { path: '/login', component: Login },
  { path: '/', component: Login },
  { path: '/register', component: Register },
  { path: '/dashboard', component: Dashboard },
  { path: '/items', component: Items },
  { path: '/create-item', component: CreateItem },
  { path: '/', redirect: '/items' }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// 🚨 Protege rotas: só permite acessar se houver token
router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('access_token')

  // se não estiver logado e tentar acessar rota diferente de login/register
  if (!token && to.path !== '/login' && to.path !== '/register') {
    next('/login') // redireciona para login
  } else {
    next() // caso contrário, deixa continuar
  }
})


export default router