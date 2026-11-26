from contas.views.cadastro_view import CadastroView
from contas.views.entrar_view import EntrarView
from contas.views.sair_view import SairView
from contas.views.perfil_view import PerfilView
from contas.views.locais_view import (
    LocalReferenciaListView,
    LocalReferenciaCreateView,
    LocalReferenciaDeleteView,
)
from contas.views.historico_view import (
    HistoricoConsultaListView,
    HistoricoLimparView,
)

__all__ = [
    'CadastroView',
    'EntrarView',
    'SairView',
    'PerfilView',
    'LocalReferenciaListView',
    'LocalReferenciaCreateView',
    'LocalReferenciaDeleteView',
    'HistoricoConsultaListView',
    'HistoricoLimparView',
]
