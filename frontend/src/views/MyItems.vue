<template>
  <div class="container mt-4">
    <h2 class="mb-4">Meus Itens</h2>

    <div class="row">
      <div class="col-md-4 mb-3" v-for="item in items" :key="item.id">
        <div class="card h-100 shadow-sm">
          <img v-if="item.imagem" :src="item.imagem" class="card-img-top" alt="Imagem do item" />
          <div class="card-body">
            <h5 class="card-title">{{ item.titulo }}</h5>
            <p class="card-text">{{ item.descricao }}</p>
            <p>
              <span class="badge bg-info">{{ item.tipo }}</span>
              <span class="badge bg-secondary">{{ item.categoria }}</span>
            </p>
            <p><strong>Local:</strong> {{ item.local }}</p>

            <!-- Observações -->
            <h6>Observações:</h6>
            <ul class="list-group mb-2">
              <li class="list-group-item" v-for="obs in item.observacoes" :key="obs.id">
                {{ obs.conteudo }}
              </li>
            </ul>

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
    return { items: [] }
  },
  async created() {
    try {
      const res = await api.get('items/meus-itens/')  // chama o endpoint correto
      this.items = res.data
    } catch (err) {
      console.error(err.response?.data || err)
    }
  }
}
</script>