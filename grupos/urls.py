from django.urls import path
from grupos import views

app_name = 'grupos'

urlpatterns = [
    path('', views.GrupoListView.as_view(), name='lista'),
    path('novo/', views.GrupoCreateView.as_view(), name='criar'),
    path('entrar-codigo/', views.GrupoEntrarCodigoView.as_view(), name='entrar_codigo'),
    path('<int:grupo_id>/', views.GrupoDetailView.as_view(), name='detalhe'),
    path('<int:grupo_id>/convidar/', views.GrupoConvidarView.as_view(), name='convidar'),
    path('<int:grupo_id>/compartilhamento/', views.CompartilhamentoUpdateView.as_view(), name='atualizar_compartilhamento'),
    path('<int:grupo_id>/notificar/', views.DispararNotificacaoView.as_view(), name='notificar'),
]
