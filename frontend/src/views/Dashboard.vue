<template>
  <div class="container mt-4">
    <h2 class="mb-4">Dashboard</h2>

    <!-- Cards rápidos -->
<div class="row mb-4">
  <div class="col-md-4 mb-3">
    <div class="card text-white bg-primary">
      <div class="card-body">
        <h5>Total de Itens</h5>
        <p class="fs-3">{{ totalItens }}</p> <!-- Aqui mostra o número -->
      </div>
    </div>
  </div>

  <div class="col-md-4 mb-3">
    <div class="card text-white bg-success">
      <div class="card-body">
        <h5>Itens Perdidos</h5>
        <p class="fs-3">{{ totalPerdidos }}</p>
      </div>
    </div>
  </div>

  <div class="col-md-4 mb-3">
    <div class="card text-dark bg-warning">
      <div class="card-body">
        <h5>Itens Encontrados</h5>
        <p class="fs-3">{{ totalEncontrados }}</p>
      </div>
    </div>
  </div>
</div>

    <!-- Gráficos -->
    <div class="row">
      <div class="col-md-6">
        <canvas id="tipoChart"></canvas>
      </div>
      <div class="col-md-6">
        <canvas id="categoriaChart"></canvas>
      </div>
    </div>
  </div>
</template>

<script>
import api from '../api.js'
import Chart from 'chart.js/auto'
import ChartDataLabels from 'chartjs-plugin-datalabels'

export default {
  data() {
    return {
      totalItens: 0,
      totalPerdidos: 0,
      totalEncontrados: 0,
      itensPorTipo: {},
      itensPorCategoria: {}
    }
  },
  async mounted() {
    try {
      // Estatísticas gerais
      const resStatus = await api.get('dashboard/itens-status/')
      this.totalItens = resStatus.data.total
      this.totalPerdidos = resStatus.data.perdidos
      this.totalEncontrados = resStatus.data.encontrados

      // Gráfico por tipo
      this.itensPorTipo = resStatus.data.itens_por_tipo || { perdido: resStatus.data.perdidos, encontrado: resStatus.data.encontrados }
      new Chart(document.getElementById('tipoChart'), {
        type: 'bar',
        data: {
          labels: Object.keys(this.itensPorTipo),
          datasets: [{
            label: 'Itens por Tipo',
            data: Object.values(this.itensPorTipo),
            backgroundColor: ['#0d6efd','#198754']
          }]
        },
        plugins: [ChartDataLabels],
        options: {
          plugins: {
            datalabels: {
              anchor: 'end',
              align: 'top',
              color: 'black',
              font: { weight: 'bold', size: 14 }
            },
            legend: { display: true },
            tooltip: { enabled: true }
          },
          responsive: true,
          scales: { y: { beginAtZero: true } }
        }
      })

      // Gráfico por categoria
      const resCat = await api.get('dashboard/itens-categoria/')
      this.itensPorCategoria = resCat.data
      new Chart(document.getElementById('categoriaChart'), {
        type: 'pie',
        data: {
          labels: Object.keys(this.itensPorCategoria),
          datasets: [{
            label: 'Itens por Categoria',
            data: Object.values(this.itensPorCategoria),
            backgroundColor: ['#0d6efd','#198754','#ffc107','#dc3545','#6c757d']
          }]
        },
        plugins: [ChartDataLabels],
        options: {
          plugins: {
            datalabels: {
              color: 'white',
              font: { weight: 'bold', size: 14 }
            },
            legend: { display: true },
            tooltip: { enabled: true }
          },
          responsive: true
        }
      })

    } catch (err) {
      console.error(err)
    }
  }
}
</script>