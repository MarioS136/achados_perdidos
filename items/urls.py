from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ItemViewSet, ObservationViewSet
from .views import ItensStatusView, ItensCategoriaView, UltimosItensView, UltimasObservacoesView
from rest_framework_nested import routers

router = routers.DefaultRouter()
router.register(r'items', ItemViewSet, basename='items') #rota /api/items/
#urlpatterns = router.urls
observacao_list = ObservationViewSet.as_view({
    'get': 'list',
    'post': 'create'
})

items_router = routers.NestedDefaultRouter(router, r'items', lookup='item')
items_router.register(r'observacoes', ObservationViewSet, basename='item-observacoes')



urlpatterns = [
    path('', include(router.urls)),
    path('', include(items_router.urls)),
    path('dashboard/itens-status/', ItensStatusView.as_view(), name='dashboard-itens-status'),
    path('dashboard/itens-categoria/', ItensCategoriaView.as_view(), name='dashboard-itens-categoria'),
    path('dashboard/ultimos-itens/', UltimosItensView.as_view(), name='dashboard-ultimos-itens'),
    path('dashboard/ultimas-observacoes/', UltimasObservacoesView.as_view(), name='dashboard-ultimas-observacoes'),

    #path('items/<int:item_pk>/observacoes/', observacao_list, name='item-observacoes'),
]







#router.register(r'items', ItemViewSet)
'''urlpatterns = [
    path('', include(router.urls)),
]'''