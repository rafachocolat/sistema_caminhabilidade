from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from alertas.exceptions import LimiteConfirmacaoAtingido, PermissaoNegadaAlerta
from alertas.models.alerta import Alerta, SituacaoAlerta, TipoIrregularidade
from alertas.models.confirmacao import StatusConfirmacao
from alertas.services.alerta_service import AlertaService
from alertas.services.confirmacao_service import ConfirmacaoService
from alertas.services.denuncia_service import DenunciaService
from contas.services.usuario_service import UsuarioService

Usuario = get_user_model()


class AlertasServiceTest(TestCase):
    def setUp(self):
        self.autor = UsuarioService.criar_usuario('Autor Alerta', 'autor@teste.com', 'senha12345', 'senha12345')
        self.outro_user = UsuarioService.criar_usuario('Outro User', 'outro@teste.com', 'senha12345', 'senha12345')

    def test_criar_e_listar_alerta(self):
        """RF006 e RF007: Criar alerta e listar com filtros."""
        alerta = AlertaService.criar(
            autor=self.autor,
            tipo=TipoIrregularidade.BURACO,
            latitude=-9.6658,
            longitude=-35.7350,
            endereco_referencia='Rua das Flores, 10',
            descricao='Buraco grande no meio da calçada',
        )
        self.assertIsNotNone(alerta.pk)
        self.assertEqual(alerta.situacao, SituacaoAlerta.ATIVO)

        lista = AlertaService.listar_alertas(tipo=TipoIrregularidade.BURACO)
        self.assertEqual(lista.count(), 1)

    def test_confirmacao_colaborativa(self):
        """RF008: Confirmação de problema e atualização de estado."""
        alerta = AlertaService.criar(
            autor=self.autor,
            tipo=TipoIrregularidade.CALCADA_QUEBRADA,
            latitude=-9.6658,
            longitude=-35.7350,
        )

        conf = ConfirmacaoService.confirmar(
            alerta_id=alerta.id,
            usuario=self.outro_user,
            situacao_informada=StatusConfirmacao.CONTINUA,
            comentario='Passei hoje e continua difícil passar com cadeira de rodas.',
        )
        self.assertEqual(conf.situacao_informada, StatusConfirmacao.CONTINUA)

        # Tentativa de confirmação repetida em curto intervalo é bloqueada (RS009)
        with self.assertRaises(LimiteConfirmacaoAtingido):
            ConfirmacaoService.confirmar(
                alerta_id=alerta.id,
                usuario=self.outro_user,
                situacao_informada=StatusConfirmacao.CONTINUA,
            )

    def test_denuncia_com_protocolo(self):
        """RF018: Registro de denúncia com protocolo único."""
        alerta = AlertaService.criar(
            autor=self.autor,
            tipo=TipoIrregularidade.DEGRAU,
            latitude=-9.6658,
            longitude=-35.7350,
        )

        denuncia = DenunciaService.denunciar(
            alerta_id=alerta.id,
            usuario=self.outro_user,
            motivo='FALSO',
            comentario='Não existe degrau nesta localização.',
        )
        self.assertTrue(denuncia.protocolo.startswith('DEN-'))
        self.assertEqual(denuncia.alerta_id, alerta.id)

    def test_edicao_anti_idor(self):
        """RF016 / RS003: Apenas autor ou admin pode editar alerta."""
        alerta = AlertaService.criar(
            autor=self.autor,
            tipo=TipoIrregularidade.BURACO,
            latitude=-9.6658,
            longitude=-35.7350,
        )

        with self.assertRaises(PermissaoNegadaAlerta):
            AlertaService.editar(
                alerta_id=alerta.id,
                usuario=self.outro_user,
                tipo=TipoIrregularidade.OBSTACULO,
                endereco_referencia='Nova Rua',
                descricao='Nova Descricao',
            )
