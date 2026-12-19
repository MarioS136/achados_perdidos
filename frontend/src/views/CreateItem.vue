<template>
  <div class="container mt-4" style="max-width: 600px;">
    <h2 class="mb-4">Criar Item</h2>
    <form @submit.prevent="createItem">
      <div class="mb-3"><input v-model="titulo" class="form-control" placeholder="Título" required/></div>
      <div class="mb-3"><textarea v-model="descricao" class="form-control" placeholder="Descrição" required></textarea></div>
      <div class="mb-3"><input v-model="tipo" class="form-control" placeholder="Tipo (perdido/encontrado)" required/></div>
      <div class="mb-3"><input v-model="categoria" class="form-control" placeholder="Categoria" required/></div>
      <div class="mb-3"><input v-model="local" class="form-control" placeholder="Local" required/></div>
      <div class="mb-3"><input type="file" class="form-control" @change="onFileChange"/></div>
      <button type="submit" class="btn btn-primary w-100">Criar Item</button>
    </form>
  </div>
</template>

<script>
import api from '../api.js'

export default {
  data() {
    return { titulo:'', descricao:'', tipo:'', categoria:'', local:'', imagem:null }
  },
  methods: {
    onFileChange(e) { this.imagem = e.target.files[0] },
    async createItem() {
      const formData = new FormData()
      formData.append('titulo', this.titulo)
      formData.append('descricao', this.descricao)
      formData.append('tipo', this.tipo)
      formData.append('categoria', this.categoria)
      formData.append('local', this.local)
      if(this.imagem) formData.append('imagem', this.imagem)

      try {
        await api.post('items/', formData)
        alert('Item criado!')
        this.titulo = this.descricao = this.tipo = this.categoria = this.local = ''
        this.imagem = null
      } catch(err) {
        console.error(err.response?.data)
        alert('Erro ao criar item')
      }
    }
  }
}
</script>