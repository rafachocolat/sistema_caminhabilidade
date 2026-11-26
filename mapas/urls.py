from django.urls import path
from mapas import views

app_name = 'mapas'

urlpatterns = [
    path('', views.MapaView.as_view(), name='geral'),
    path('trajeto/', views.TrajetoView.as_view(), name='trajeto'),
    path('api/marcadores/', views.MapaMarcadoresApiView.as_view(), name='api_marcadores'),
]
