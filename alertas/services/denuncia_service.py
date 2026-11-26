from django.db import transaction

from alertas.exceptions import AlertaNaoEncontrado
from alertas.models.alerta import Alerta, SituacaoAlerta
from alertas.models.auditoria import AuditoriaAlerta
from alertas.models.denuncia import DenunciaAlerta


class DenunciaService:
    @staticmethod
    def denunciar(
        alerta_id: int,
        usuario,
        motivo: str,
        comentario: str = '',
    ) -> DenunciaAlerta:
        """Registra denúncia contra alerta com protocolo único e auditoria (RF018)."""
        try:
            alerta = Alerta.objects.get(pk=alerta_id)
        except Alerta.DoesNotExist as exc:
            raise AlertaNaoEncontrado('Alerta não encontrado.') from exc

        with transaction.atomic():
            denuncia = DenunciaAlerta.objects.create(
                alerta=alerta,
                usuario=usuario,
                motivo=motivo,
                comentario=comentario.strip(),
            )

            # Se houver 3 denúncias ativas, coloca o alerta em análise
            total_denuncias = DenunciaAlerta.objects.filter(alerta=alerta, resolvida=False).count()
            if total_denuncias >= 3 and alerta.situacao == SituacaoAlerta.ATIVO:
                alerta.situacao = SituacaoAlerta.EM_ANALISE
                alerta.save(update_fields=['situacao', 'atualizado_em'])

            AuditoriaAlerta.objects.create(
                alerta=alerta,
                usuario=usuario,
                acao='DENUNCIA',
                detalhes=f"Denúncia registrada sob o protocolo {denuncia.protocolo} ({denuncia.get_motivo_display()}).",
            )

        return denuncia
