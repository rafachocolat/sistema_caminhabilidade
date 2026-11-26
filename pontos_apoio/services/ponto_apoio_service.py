from pontos_apoio.exceptions import PontoApoioNaoEncontrado
from pontos_apoio.models.ponto_apoio import PontoApoio, StatusModeracao


class PontoApoioService:
    @staticmethod
    def listar_aprovados(categoria: str = '', termo_busca: str = ''):
        """Lista pontos de apoio aprovados com suporte a filtros (RF009)."""
        qs = PontoApoio.objects.filter(status_moderacao=StatusModeracao.APROVADO)
        if categoria:
            qs = qs.filter(categoria=categoria)
        if termo_busca:
            qs = qs.filter(nome__icontains=termo_busca) | qs.filter(endereco_referencia__icontains=termo_busca)
        return qs.order_by('-criado_em')

    @staticmethod
    def obter_por_id(ponto_id: int) -> PontoApoio:
        """Obtém um ponto de apoio específico pelo ID."""
        try:
            return PontoApoio.objects.select_related('autor').get(pk=ponto_id)
        except PontoApoio.DoesNotExist as exc:
            raise PontoApoioNaoEncontrado('Ponto de apoio não encontrado.') from exc

    @staticmethod
    def criar(
        autor,
        categoria: str,
        nome: str,
        latitude: float,
        longitude: float,
        endereco_referencia: str = '',
        descricao: str = '',
    ) -> PontoApoio:
        """Registra novo ponto de apoio na comunidade (RF009)."""
        # Por padrão, novos pontos podem entrar como aprovados ou pendentes
        status = StatusModeracao.APROVADO if autor.is_staff else StatusModeracao.APROVADO
        return PontoApoio.objects.create(
            autor=autor,
            categoria=categoria,
            nome=nome.strip(),
            latitude=latitude,
            longitude=longitude,
            endereco_referencia=endereco_referencia.strip(),
            descricao=descricao.strip(),
            status_moderacao=status,
        )

    @staticmethod
    def moderar(ponto_id: int, novo_status: str) -> PontoApoio:
        """Altera status de moderação do ponto de apoio."""
        ponto = PontoApoioService.obter_por_id(ponto_id)
        ponto.status_moderacao = novo_status
        ponto.save(update_fields=['status_moderacao'])
        return ponto
