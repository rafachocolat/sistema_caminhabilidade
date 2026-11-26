from django.conf import settings
from django.db import models


class CategoriaPonto(models.TextChoices):
    BANCO = 'BANCO', 'Banco de descanso'
    SOMBRA = 'SOMBRA', 'Área com sombra / Árvore'
    BEBEDOURO = 'BEBEDOURO', 'Bebedouro / Água potável'
    BANHEIRO = 'BANHEIRO', 'Banheiro público acessível'
    PONTO_ABRIGO = 'PONTO_ABRIGO', 'Ponto de ônibus coberto com assento'
    RAMPA_PUBLICA = 'RAMPA_PUBLICA', 'Rampa de acesso adequada'


class StatusModeracao(models.TextChoices):
    PENDENTE = 'PENDENTE', 'Em análise'
    APROVADO = 'APROVADO', 'Aprovado'
    REJEITADO = 'REJEITADO', 'Rejeitado'


class PontoApoio(models.Model):
    autor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='pontos_apoio_cadastrados'
    )
    categoria = models.CharField(
        'Categoria',
        max_length=20,
        choices=CategoriaPonto.choices
    )
    nome = models.CharField('Nome / Título do ponto de apoio', max_length=120)
    descricao = models.TextField('Descrição', blank=True)
    latitude = models.DecimalField('Latitude', max_digits=9, decimal_places=6)
    longitude = models.DecimalField('Longitude', max_digits=9, decimal_places=6)
    endereco_referencia = models.CharField('Endereço / Referência', max_length=255, blank=True)
    status_moderacao = models.CharField(
        'Status de moderação',
        max_length=20,
        choices=StatusModeracao.choices,
        default=StatusModeracao.APROVADO
    )
    criado_em = models.DateTimeField('Criado em', auto_now_add=True)

    class Meta:
        verbose_name = 'Ponto de Apoio'
        verbose_name_plural = 'Pontos de Apoio'
        ordering = ['-criado_em']

    def __str__(self):
        return f"{self.get_categoria_display()} - {self.nome}"
