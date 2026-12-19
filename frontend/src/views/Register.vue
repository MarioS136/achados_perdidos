<template>
  <div class="container mt-5" style="max-width: 500px;">
    <h2 class="mb-4 text-center">Registrar Usuário</h2>
    <form @submit.prevent="registerUser">
      <div class="mb-3"><input v-model="username" class="form-control" placeholder="Username" required /></div>
      <div class="mb-3"><input v-model="email" type="email" class="form-control" placeholder="Email" required /></div>
      <div class="mb-3"><input v-model="bi" class="form-control" placeholder="BI" required /></div>
      <div class="mb-3"><input v-model="numero_estudante" class="form-control" placeholder="Número Estudante" required /></div>
      <div class="mb-3"><input v-model="password" type="password" class="form-control" placeholder="Senha" required /></div>
      <button type="submit" class="btn btn-success w-100">Criar Usuário</button>
    </form>
    <p class="mt-3 text-center" :class="message.includes('Erro') ? 'text-danger' : 'text-success'">{{ message }}</p>
  </div>
</template>

<script>
import api from '../api.js'

export default {
  data() {
    return { username:'', email:'', bi:'', numero_estudante:'', password:'', message:'' }
  },
  methods: {
    async registerUser() {
      try {
        await api.post('register/', {
          username: this.username,
          email: this.email,
          bi: this.bi,
          numero_estudante: this.numero_estudante,
          password: this.password
        })
        this.message = 'Usuário criado com sucesso!'
        this.username = this.email = this.bi = this.numero_estudante = this.password = ''
      } catch (err) {
        this.message = err.response?.data?.detail || 'Erro ao criar usuário'
      }
    }
  }
}
</script>