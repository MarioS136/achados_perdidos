from django.test import TestCase
from django.urls import path
from .views import DashboardView
from .views import itens_status, itens_categoria

urlpatterns = [
    path('', DashboardView.as_view()),
    path('itens-status/', itens_status, name='itens-status'),
    path('itens-categoria/', itens_categoria, name='itens-categoria'),
]