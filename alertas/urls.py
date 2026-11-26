from django.urls import path
from alertas import views

app_name = 'alertas'

urlpatterns = [
    path('', views.AlertaListView.as_view(), name='lista'),
    path('novo/', views.AlertaCreateView.as_view(), name='criar'),
    path('<int:alerta_id>/', views.AlertaDetailView.as_view(), name='detalhe'),
    path('<int:alerta_id>/editar/', views.AlertaUpdateView.as_view(), name='editar'),
    path('<int:alerta_id>/remover/', views.AlertaRemoverView.as_view(), name='remover'),
    path('<int:alerta_id>/confirmar/', views.ConfirmarAlertaView.as_view(), name='confirmar'),
    path('<int:alerta_id>/denunciar/', views.DenunciarAlertaView.as_view(), name='denunciar'),
]
