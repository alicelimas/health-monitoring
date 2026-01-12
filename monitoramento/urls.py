from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('historico/', views.historico, name='historico'),
    path('adicionar/', views.adicionar_medicao, name='adicionar'),
    path('editar/<int:pk>/', views.editar_medicao, name='editar'),
    path('excluir/<int:pk>/', views.excluir_medicao, name='excluir'),
    path('exportar/', views.exportar_csv, name='exportar'),
]