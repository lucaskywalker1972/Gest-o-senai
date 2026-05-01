from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    # Rotas de Equipamentos
    path('cadastrar/', views.cadastrar_equipamento, name='cadastrar_equipamento'),
    path('editar/<int:pk>/', views.editar_equipamento, name='editar_equipamento'),
    path('excluir/<int:pk>/', views.excluir_equipamento, name='excluir_equipamento'),

    # Rotas de Manutenção
    path('manutencao/registrar/', views.registrar_manutencao, name='registrar_manutencao'),
    path('manutencao/historico/<int:pk>/', views.historico_manutencao, name='historico_manutencao'),

    # Rota de Relatório
    path('relatorio/', views.relatorio_pdf, name='relatorio_pdf'),
]