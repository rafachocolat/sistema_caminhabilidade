from django.contrib.auth import get_user_model
from django.test import TestCase

from contas.models.local_referencia import LocalReferencia, TipoLocal
from contas.services.local_referencia_service import LocalReferenciaService
from contas.services.usuario_service import UsuarioService
from grupos.models.compartilhamento import EstadoCompartilhamento
from grupos.models.membro import PapelMembro, StatusConvite
from grupos.models.notificacao import TipoEvento
from grupos.services.grupo_service import GrupoService
from grupos.services.localizacao_service import LocalizacaoService
from grupos.services.notificacao_service import NotificacaoService

Usuario = get_user_model()


class GruposServiceTest(TestCase):
    def setUp(self):
        self.criador = UsuarioService.criar_usuario('Criador Grupo', 'criador@teste.com', 'senha12345', 'senha12345')
        self.membro = UsuarioService.criar_usuario('Membro Convidado', 'membro@teste.com', 'senha12345', 'senha12345')

    def test_criar_grupo_e_convidar(self):
        """RF010: Criação de grupo de confiança e convite por e-mail."""
        grupo = GrupoService.criar_grupo(
            criador=self.criador,
            nome='Apoio Família',
            descricao='Caminhadas seguras e acompanhamento',
        )
        self.assertIsNotNone(grupo.pk)
        self.assertTrue(len(grupo.codigo_acesso) >= 6)

        # Convidar membro
        convite = GrupoService.convidar_por_email(
            grupo_id=grupo.id,
            usuario_solicitante=self.criador,
            email_convidado='membro@teste.com',
        )
        self.assertEqual(convite.status_convite, StatusConvite.PENDENTE)

    def test_compartilhar_localizacao(self):
        """RF011 / RS004: Compartilhamento de localização voluntário com permissão."""
        grupo = GrupoService.criar_grupo(self.criador, 'Grupo Mobilidade')

        comp = LocalizacaoService.atualizar_compartilhamento(
            usuario=self.criador,
            grupo_id=grupo.id,
            estado=EstadoCompartilhamento.ATIVO,
            latitude=-9.6658,
            longitude=-35.7350,
        )
        self.assertEqual(comp.estado, EstadoCompartilhamento.ATIVO)
        self.assertTrue(comp.permissao_concedida)

        ativas = LocalizacaoService.listar_localizacoes_ativas(grupo.id, self.criador)
        self.assertEqual(ativas.count(), 1)

    def test_notificacao_chegada_saida(self):
        """RF013: Notificação de chegada ou saída de local de referência salvo."""
        grupo = GrupoService.criar_grupo(self.criador, 'Grupo Alerta')
        local = LocalReferenciaService.criar(
            usuario=self.criador,
            nome='Centro Médico',
            endereco='Av. Saúde, 500',
            latitude=-9.6658,
            longitude=-35.7350,
            tipo_local=TipoLocal.SAUDE,
        )

        notif = NotificacaoService.disparar_notificacao(
            usuario=self.criador,
            grupo_id=grupo.id,
            local_id=local.id,
            evento=TipoEvento.CHEGADA,
        )
        self.assertEqual(notif.evento, TipoEvento.CHEGADA)
        self.assertIn('chegou em Centro Médico', notif.mensagem)
