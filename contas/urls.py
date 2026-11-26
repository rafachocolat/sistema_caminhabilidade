from django.urls import path
from contas import views

app_name = 'contas'

urlpatterns = [
    path('cadastro/', views.CadastroView.as_view(), name='cadastro'),
    path('entrar/', views.EntrarView.as_view(), name='entrar'),
    path('sair/', views.SairView.as_view(), name='sair'),
    path('perfil/', views.PerfilView.as_view(), name='perfil'),
    path('locais/', views.LocalReferenciaListView.as_view(), name='locais_listar'),
    path('locais/novo/', views.LocalReferenciaCreateView.as_view(), name='locais_criar'),
    path('locais/<int:local_id>/excluir/', views.LocalReferenciaDeleteView.as_view(), name='locais_excluir'),
    path('historico/', views.HistoricoConsultaListView.as_view(), name='historico'),
    path('historico/limpar/', views.HistoricoLimparView.as_view(), name='historico_limpar'),
]
