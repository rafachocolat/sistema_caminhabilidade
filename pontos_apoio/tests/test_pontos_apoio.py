from django.contrib.auth import get_user_model
from django.test import TestCase

from contas.services.usuario_service import UsuarioService
from pontos_apoio.models.ponto_apoio import CategoriaPonto, StatusModeracao
from pontos_apoio.services.ponto_apoio_service import PontoApoioService

Usuario = get_user_model()


class PontosApoioServiceTest(TestCase):
    def setUp(self):
        self.user = UsuarioService.criar_usuario('User Pontos', 'pontos@teste.com', 'senha12345', 'senha12345')

    def test_criar_e_listar_ponto_apoio(self):
        """RF009: Cadastro de pontos de apoio (bancos, sombra, água)."""
        ponto = PontoApoioService.criar(
            autor=self.user,
            categoria=CategoriaPonto.BANCO,
            nome='Banco com Sombra',
            endereco_referencia='Praça Central',
            latitude=-9.6658,
            longitude=-35.7350,
            descricao='Banco de madeira reformado sob árvore frondosa.',
        )
        self.assertIsNotNone(ponto.pk)
        self.assertEqual(ponto.status_moderacao, StatusModeracao.APROVADO)

        lista = PontoApoioService.listar_aprovados(categoria=CategoriaPonto.BANCO)
        self.assertEqual(lista.count(), 1)
