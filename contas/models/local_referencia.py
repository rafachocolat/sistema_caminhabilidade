from django.conf import settings
from django.db import models


class TipoLocal(models.TextChoices):
    CASA = 'CASA', 'Casa'
    TRABALHO = 'TRABALHO', 'Trabalho'
    TRANSPORTE = 'TRANSPORTE', 'Ponto de transporte público'
    SAUDE = 'SAUDE', 'Posto de Saúde / Hospital'
    LAZER = 'LAZER', 'Parque / Lazer'
    OUTRO = 'OUTRO', 'Outro local de referência'


class LocalReferencia(models.Model):
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='locais_referencia'
    )
    nome = models.CharField('Nome do local', max_length=100)
    endereco = models.CharField('Endereço', max_length=255, blank=True)
    latitude = models.DecimalField('Latitude', max_digits=9, decimal_places=6)
    longitude = models.DecimalField('Longitude', max_digits=9, decimal_places=6)
    tipo_local = models.CharField(
        'Tipo do local',
        max_length=20,
        choices=TipoLocal.choices,
        default=TipoLocal.OUTRO
    )
    criado_em = models.DateTimeField('Criado em', auto_now_add=True)

    class Meta:
        verbose_name = 'Local de Referência'
        verbose_name_plural = 'Locais de Referência'
        ordering = ['-criado_em']

    def __str__(self):
        return f"{self.nome} ({self.get_tipo_local_display()})"
