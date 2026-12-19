<template>
  <div class="container mt-5" style="max-width: 400px;">
    <h2 class="mb-4 text-center">Login</h2>
    <form @submit.prevent="loginUser">
      <div class="mb-3">
        <input v-model="username" type="text" class="form-control" placeholder="Username" required />
      </div>
      <div class="mb-3">
        <input v-model="password" type="password" class="form-control" placeholder="Senha" required />
      </div>
      <button type="submit" class="btn btn-primary w-100">Entrar</button>
    </form>
    <p class="text-danger mt-3 text-center" v-if="error">{{ error }}</p>
  </div>
</template>

<script>
import api from '../api.js'

export default {
  data() {
    return { username: '', password: '', error: '' }
  },
  methods: {
    async loginUser() {
      try {
        const res = await api.post('token/', {
          username: this.username.trim(),
          password: this.password.trim()
        })
        localStorage.setItem('access_token', res.data.access)
        localStorage.setItem('refresh_token', res.data.refresh)
        this.$router.push('/dashboard')
      } catch {
        this.error = 'Usuário ou senha inválidos'
      }
    }
  }
}
</script>