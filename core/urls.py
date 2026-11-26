from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('mapas.urls')),
    path('contas/', include('contas.urls')),
    path('alertas/', include('alertas.urls')),
    path('pontos-apoio/', include('pontos_apoio.urls')),
    path('grupos/', include('grupos.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
