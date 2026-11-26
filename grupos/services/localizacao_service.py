from grupos.models.compartilhamento import CompartilhamentoLocalizacao, EstadoCompartilhamento
from grupos.services.grupo_service import GrupoService


class LocalizacaoService:
    @staticmethod
    def atualizar_compartilhamento(
        usuario,
        grupo_id: int,
        estado: str,
        latitude: float = None,
        longitude: float = None,
    ) -> CompartilhamentoLocalizacao:
        """Ativa, pausa ou encerra o compartilhamento de localização com o grupo (RF011 / RS004)."""
        grupo = GrupoService.obter_grupo_para_membro(grupo_id, usuario)

        compartilhamento, _ = CompartilhamentoLocalizacao.objects.get_or_create(
            usuario=usuario,
            grupo=grupo,
        )

        compartilhamento.estado = estado
        compartilhamento.permissao_concedida = (estado != EstadoCompartilhamento.ENCERRADO)

        if latitude is not None and longitude is not None and estado == EstadoCompartilhamento.ATIVO:
            compartilhamento.latitude = latitude
            compartilhamento.longitude = longitude

        compartilhamento.save()
        return compartilhamento

    @staticmethod
    def listar_localizacoes_ativas(grupo_id: int, usuario):
        """Retorna localizações ativas compartilhadas no grupo com membros autorizados (RF011 / RS004)."""
        grupo = GrupoService.obter_grupo_para_membro(grupo_id, usuario)
        return CompartilhamentoLocalizacao.objects.select_related('usuario').filter(
            grupo=grupo,
            estado=EstadoCompartilhamento.ATIVO,
            permissao_concedida=True,
            latitude__isnull=False,
            longitude__isnull=False,
        )
