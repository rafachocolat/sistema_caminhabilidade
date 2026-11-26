from django.conf import settings
from django.db import models
from django.utils import timezone


class TipoIrregularidade(models.TextChoices):
    BURACO = 'BURACO', 'Buraco na calçada'
    CALCADA_QUEBRADA = 'CALCADA_QUEBRADA', 'Calçada quebrada / irregular'
    DEGRAU = 'DEGRAU', 'Degrau ou desnível sem rampa'
    OBSTACULO = 'OBSTACULO', 'Obstáculo no caminho (poste, entulho, árvore)'
    AUSENCIA_RAMPA = 'AUSENCIA_RAMPA', 'Ausência de rampa de acessibilidade'
    PISO_TATIL_DANIFICADO = 'PISO_TATIL', 'Piso tátil ausente ou danificado'
    OUTRO = 'OUTRO', 'Outro problema de caminhabilidade'


class SituacaoAlerta(models.TextChoices):
    ATIVO = 'ATIVO', 'Problema ativo'
    EM_ANALISE = 'EM_ANALISE', 'Em análise'
    CORRIGIDO = 'CORRIGIDO', 'Problema corrigido'
    DESATUALIZADO = 'DESATUALIZADO', 'Desatualizado'
    REMOVIDO = 'REMOVIDO', 'Removido'


class Alerta(models.Model):
    autor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='alertas_criados'
    )
    tipo = models.CharField(
        'Tipo de problema',
        max_length=30,
        choices=TipoIrregularidade.choices
    )
    descricao = models.TextField('Descrição do problema', blank=True)
    latitude = models.DecimalField('Latitude', max_digits=9, decimal_places=6)
    longitude = models.DecimalField('Longitude', max_digits=9, decimal_places=6)
    endereco_referencia = models.CharField('Endereço / Referência', max_length=255, blank=True)
    foto = models.ImageField('Foto do local', upload_to='alertas/%Y/%m/', blank=True, null=True)
    situacao = models.CharField(
        'Situação',
        max_length=20,
        choices=SituacaoAlerta.choices,
        default=SituacaoAlerta.ATIVO
    )
    motivo_remocao = models.TextField('Motivo da solicitação de remoção', blank=True)
    criado_em = models.DateTimeField('Criado em', auto_now_add=True)
    atualizado_em = models.DateTimeField('Atualizado em', auto_now=True)

    class Meta:
        verbose_name = 'Alerta de Irregularidade'
        verbose_name_plural = 'Alertas de Irregularidade'
        ordering = ['-criado_em']
        indexes = [
            models.Index(fields=['situacao', '-criado_em']),
            models.Index(fields=['tipo']),
        ]

    def __str__(self):
        return f"{self.get_tipo_display()} em {self.endereco_referencia or 'localização marcada'}"

    @property
    def idade_formatada(self):
        """Calcula tempo decorrido legível (RNF007)."""
        delta = timezone.now() - self.atualizado_em
        if delta.days == 0:
            horas = delta.seconds // 3600
            if horas == 0:
                minutos = max(1, delta.seconds // 60)
                return f"há {minutos} min"
            return f"há {horas} h"
        elif delta.days == 1:
            return "ontem"
        return f"há {delta.days} dias"
