from django.urls import path
from pontos_apoio import views

app_name = 'pontos_apoio'

urlpatterns = [
    path('', views.PontoApoioListView.as_view(), name='lista'),
    path('novo/', views.PontoApoioCreateView.as_view(), name='criar'),
    path('<int:ponto_id>/', views.PontoApoioDetailView.as_view(), name='detalhe'),
]
