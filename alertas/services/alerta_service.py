from django.db import transaction

from alertas.exceptions import AlertaNaoEncontrado, PermissaoNegadaAlerta
from alertas.models.alerta import Alerta, SituacaoAlerta
from alertas.models.auditoria import AuditoriaAlerta


class AlertaService:
    @staticmethod
    def listar_alertas(tipo: str = '', situacao: str = '', termo_busca: str = ''):
        """Lista alertas aplicando filtros de tipo, situação e busca por endereço (RF007)."""
        qs = Alerta.objects.select_related('autor').all()

        if situacao:
            qs = qs.filter(situacao=situacao)
        else:
            # Por padrão, exibe ativos e em análise
            qs = qs.exclude(situacao=SituacaoAlerta.REMOVIDO)

        if tipo:
            qs = qs.filter(tipo=tipo)

        if termo_busca:
            qs = qs.filter(endereco_referencia__icontains=termo_busca)

        return qs.order_by('-criado_em')

    @staticmethod
    def obter_por_id(alerta_id: int) -> Alerta:
        """Obtém detalhes de um alerta ou levanta AlertaNaoEncontrado (RF015)."""
        try:
            return Alerta.objects.select_related('autor').prefetch_related('confirmacoes__usuario').get(pk=alerta_id)
        except Alerta.DoesNotExist as exc:
            raise AlertaNaoEncontrado('Alerta não encontrado.') from exc

    @staticmethod
    def obter_para_edicao(alerta_id: int, usuario) -> Alerta:
        """Obtém alerta verificando se o usuário é autor ou administrador (Anti-IDOR / RS003)."""
        alerta = AlertaService.obter_por_id(alerta_id)
        if alerta.autor_id != usuario.id and not usuario.is_staff:
            raise PermissaoNegadaAlerta('Você não tem permissão para alterar este alerta.')
        return alerta

    @staticmethod
    def criar(
        autor,
        tipo: str,
        latitude: float,
        longitude: float,
        endereco_referencia: str = '',
        descricao: str = '',
        foto=None,
    ) -> Alerta:
        """Cadastra nova irregularidade com auditoria atômica (RF006 / RNF005 / RS011)."""
        with transaction.atomic():
            alerta = Alerta.objects.create(
                autor=autor,
                tipo=tipo,
                latitude=latitude,
                longitude=longitude,
                endereco_referencia=endereco_referencia.strip(),
                descricao=descricao.strip(),
                foto=foto,
                situacao=SituacaoAlerta.ATIVO,
            )

            AuditoriaAlerta.objects.create(
                alerta=alerta,
                usuario=autor,
                acao='CRIACAO',
                detalhes=f"Alerta criado com tipo {alerta.get_tipo_display()} em ({latitude}, {longitude}).",
            )

        return alerta

    @staticmethod
    def editar(
        alerta_id: int,
        usuario,
        tipo: str,
        endereco_referencia: str,
        descricao: str,
        foto=None,
    ) -> Alerta:
        """Edita dados do alerta por autor ou admin com auditoria (RF016 / RS011)."""
        alerta = AlertaService.obter_para_edicao(alerta_id, usuario)

        with transaction.atomic():
            alerta.tipo = tipo
            alerta.endereco_referencia = endereco_referencia.strip()
            alerta.descricao = descricao.strip()
            if foto:
                alerta.foto = foto
            alerta.save()

            AuditoriaAlerta.objects.create(
                alerta=alerta,
                usuario=usuario,
                acao='EDICAO',
                detalhes="Dados do alerta foram atualizados pelo autor/administrador.",
            )

        return alerta

    @staticmethod
    def solicitar_remocao(alerta_id: int, usuario, motivo: str) -> Alerta:
        """Solicita remoção ou remove o alerta mantendo justificativa e auditoria (RF016)."""
        alerta = AlertaService.obter_para_edicao(alerta_id, usuario)

        with transaction.atomic():
            alerta.situacao = SituacaoAlerta.REMOVIDO
            alerta.motivo_remocao = motivo.strip()
            alerta.save()

            AuditoriaAlerta.objects.create(
                alerta=alerta,
                usuario=usuario,
                acao='REMOCAO_SOLICITADA',
                detalhes=f"Remoção solicitada. Motivo: {motivo.strip()}",
            )

        return alerta
