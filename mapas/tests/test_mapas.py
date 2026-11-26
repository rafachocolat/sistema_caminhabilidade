from django.contrib.auth import get_user_model
from django.test import TestCase

from contas.models.historico_consulta import HistoricoConsulta
from contas.services.usuario_service import UsuarioService
from mapas.services.mapa_service import MapaService
from mapas.services.rota_service import RotaService

Usuario = get_user_model()


class MapasServiceTest(TestCase):
    def setUp(self):
        self.user = UsuarioService.criar_usuario('User Mapa', 'mapa@teste.com', 'senha12345', 'senha12345')

    def test_marcadores_mapa(self):
        """RF004: Retorna marcadores formatados para o mapa."""
        marcadores = MapaService.obter_marcadores()
        self.assertIsInstance(marcadores, list)

    def test_calcular_trajeto_com_acessibilidade_e_historico(self):
        """RF005 e RF017: Calcula trajeto acessível e registra no histórico do usuário."""
        resultado = RotaService.calcular_trajeto(
            origem='Praça das Flores',
            destino='Posto de Saúde Central',
            evitar_degraus=True,
            exigir_rampas=True,
            usuario=self.user,
        )
        self.assertIn('alternativas', resultado)
        self.assertIn('limitacoes', resultado)
        self.assertGreater(len(resultado['alternativas']), 0)

        # Histórico registrado (RF017)
        hist = HistoricoConsulta.objects.filter(usuario=self.user)
        self.assertEqual(hist.count(), 1)
        self.assertEqual(hist.first().origem, 'Praça das Flores')
