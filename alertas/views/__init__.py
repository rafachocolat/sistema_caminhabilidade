from alertas.views.alerta_views import (
    AlertaListView,
    AlertaCreateView,
    AlertaDetailView,
    AlertaUpdateView,
    AlertaRemoverView,
)
from alertas.views.confirmacao_views import (
    ConfirmarAlertaView,
    DenunciarAlertaView,
)

__all__ = [
    'AlertaListView',
    'AlertaCreateView',
    'AlertaDetailView',
    'AlertaUpdateView',
    'AlertaRemoverView',
    'ConfirmarAlertaView',
    'DenunciarAlertaView',
]
