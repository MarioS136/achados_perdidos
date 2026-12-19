<template>
  <div class="container mt-4" style="max-width: 600px;">
    <h2 class="mb-4">Adicionar Observação</h2>
    <form @submit.prevent="addObservation">
      <div class="mb-3">
        <textarea v-model="conteudo" class="form-control" placeholder="Escreva a observação" required></textarea>
      </div>
      <button type="submit" class="btn btn-primary w-100">Adicionar</button>
    </form>
    <p class="mt-2 text-success" v-if="message">{{ message }}</p>
  </div>
</template>

<script>
import api from '../api.js'

export default {
  props: ['itemId'],  // id do item ao qual a observação pertence
  data() {
    return {
      conteudo: '',
      message: ''
    }
  },
  methods: {
    async addObservation() {
      try {
        await api.post(`items/${this.itemId}/observacoes/`, { conteudo: this.conteudo })
        this.message = 'Observação adicionada!'
        this.conteudo = ''
      } catch (err) {
        console.error(err)
        this.message = 'Erro ao adicionar observação'
      }
    }
  }
}
</script>