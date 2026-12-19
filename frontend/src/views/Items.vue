<template>
  <div class="container mt-4">

    <h2 class="mb-4">Itens</h2>

    <!-- Filtros -->
    <div class="row mb-3">
      <div class="col-md-4 mb-2">
        <input v-model="search" class="form-control" placeholder="Buscar por título..." />
      </div>

      <div class="col-md-3 mb-2">
        <select v-model="tipo" class="form-control">
          <option value="">Todos os tipos</option>
          <option value="perdido">Perdido</option>
          <option value="encontrado">Encontrado</option>
        </select>
      </div>

      <div class="col-md-3 mb-2">
        <input v-model="categoria" class="form-control" placeholder="Filtrar por categoria" />
      </div>
    </div>

    <!-- Lista de itens em cards -->
    <div class="row">
      <div class="col-md-4 mb-3" v-for="item in filteredItems" :key="item.id">
        <div class="card h-100 shadow-sm">
          <img v-if="item.imagem" :src="item.imagem" class="card-img-top" alt="Imagem do item">
          <div class="card-body">
            <h5 class="card-title">{{ item.titulo }}</h5>
            <p class="card-text">{{ item.descricao }}</p>
            <p>
              <span class="badge bg-info">{{ item.tipo }}</span>
              <span class="badge bg-secondary">{{ item.categoria }}</span>
            </p>

            <!-- Observações -->
            <h6>Observações:</h6>
            <ul class="list-group mb-2">
              <li class="list-group-item" v-for="obs in item.observacoes" :key="obs.id">
                {{ obs.conteudo }}
              </li>
            </ul>

            <!-- Form para adicionar observação -->
            <ObservationForm :itemId="item.id" />
          </div>
        </div>
      </div>
    </div>

  </div>
</template>

<script>
import api from '../api.js'
import ObservationForm from './ObservationForm.vue'

export default {
  components: { ObservationForm },
  data() {
    return {
      items: [],
      search: '',
      tipo: '',
      categoria: ''
    }
  },
  computed: {
    filteredItems() {
      return this.items.filter(item => {
        return (
          (!this.search || item.titulo.toLowerCase().includes(this.search.toLowerCase())) &&
          (!this.tipo || item.tipo === this.tipo) &&
          (!this.categoria || item.categoria.toLowerCase().includes(this.categoria.toLowerCase()))
        )
      })
    }
  },
  async created() {
    try {
      const res = await api.get('items/?include_observacoes=true')
      this.items = res.data
    } catch (err) {
      console.error(err)
    }
  }
}
</script>