from contas.models.local_referencia import LocalReferencia
from grupos.models.notificacao import NotificacaoChegadaSaida, TipoEvento
from grupos.services.grupo_service import GrupoService


class NotificacaoService:
    @staticmethod
    def disparar_notificacao(
        usuario,
        grupo_id: int,
        local_id: int,
        evento: str,
    ) -> NotificacaoChegadaSaida:
        """Gera notificação voluntária de chegada ou saída para o grupo de confiança (RF013)."""
        grupo = GrupoService.obter_grupo_para_membro(grupo_id, usuario)
        local = LocalReferencia.objects.get(pk=local_id)

        evento_nome = 'chegou em' if evento == TipoEvento.CHEGADA else 'saiu de'
        mensagem = f"{usuario.nome_completo or usuario.email} {evento_nome} {local.nome} com segurança."

        return NotificacaoChegadaSaida.objects.create(
            usuario=usuario,
            grupo=grupo,
            local=local,
            evento=evento,
            mensagem=mensagem,
        )

    @staticmethod
    def listar_notificacoes_do_grupo(grupo_id: int, usuario):
        """Lista histórico recente de notificações do grupo."""
        grupo = GrupoService.obter_grupo_para_membro(grupo_id, usuario)
        return NotificacaoChegadaSaida.objects.select_related('usuario', 'local').filter(grupo=grupo)[:20]
