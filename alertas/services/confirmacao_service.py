from datetime import timedelta
from django.db import transaction
from django.utils import timezone

from alertas.exceptions import AlertaNaoEncontrado, LimiteConfirmacaoAtingido
from alertas.models.alerta import Alerta, SituacaoAlerta
from alertas.models.auditoria import AuditoriaAlerta
from alertas.models.confirmacao import ConfirmacaoAlerta, StatusConfirmacao


class ConfirmacaoService:
    @staticmethod
    def confirmar(
        alerta_id: int,
        usuario,
        situacao_informada: str,
        comentario: str = '',
    ) -> ConfirmacaoAlerta:
        """Registra confirmação colaborativa do alerta (RF008 / RS009)."""
        try:
            alerta = Alerta.objects.get(pk=alerta_id)
        except Alerta.DoesNotExist as exc:
            raise AlertaNaoEncontrado('Alerta não encontrado.') from exc

        # Proteção contra spam de votos repetidos pelo mesmo usuário nas últimas 2 horas (RS009)
        limite_tempo = timezone.now() - timedelta(hours=2)
        ja_confirmou = ConfirmacaoAlerta.objects.filter(
            alerta=alerta,
            usuario=usuario,
            criado_em__gte=limite_tempo,
        ).exists()

        if ja_confirmou:
            raise LimiteConfirmacaoAtingido('Você já enviou uma confirmação para este alerta recentemente.')

        with transaction.atomic():
            confirmacao = ConfirmacaoAlerta.objects.create(
                alerta=alerta,
                usuario=usuario,
                situacao_informada=situacao_informada,
                comentario=comentario.strip(),
            )

            # Lógica colaborativa de atualização de estado:
            # Se for informada correção e houver pelo menos 2 confirmações de correção, atualiza alerta para CORRIGIDO
            if situacao_informada == StatusConfirmacao.CORRIGIDO:
                total_corrigido = ConfirmacaoAlerta.objects.filter(
                    alerta=alerta,
                    situacao_informada=StatusConfirmacao.CORRIGIDO
                ).count()
                if total_corrigido >= 2:
                    alerta.situacao = SituacaoAlerta.CORRIGIDO
                    alerta.save(update_fields=['situacao', 'atualizado_em'])
            elif situacao_informada == StatusConfirmacao.CONTINUA:
                # Se alguém confirmou que continua, volta para ATIVO caso estivesse em análise
                if alerta.situacao in (SituacaoAlerta.EM_ANALISE, SituacaoAlerta.DESATUALIZADO):
                    alerta.situacao = SituacaoAlerta.ATIVO
                    alerta.save(update_fields=['situacao', 'atualizado_em'])

            AuditoriaAlerta.objects.create(
                alerta=alerta,
                usuario=usuario,
                acao='CONFIRMACAO',
                detalhes=f"Confirmação: {confirmacao.get_situacao_informada_display()}.",
            )

        return confirmacao
