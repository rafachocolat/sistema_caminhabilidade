from django.conf import settings
from django.db import models


class TipoConsulta(models.TextChoices):
    TRAJETO = 'TRAJETO', 'Consulta de Trajeto a Pé'
    LOCAL = 'LOCAL', 'Busca de Local ou Alerta'


class HistoricoConsulta(models.Model):
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='historico_consultas'
    )
    tipo_consulta = models.CharField(
        'Tipo de consulta',
        max_length=20,
        choices=TipoConsulta.choices,
        default=TipoConsulta.TRAJETO
    )
    origem = models.CharField('Origem', max_length=255)
    destino = models.CharField('Destino', max_length=255, blank=True)
    filtros_aplicados = models.CharField('Filtros aplicados', max_length=255, blank=True)
    data_consulta = models.DateTimeField('Data da consulta', auto_now_add=True)

    class Meta:
        verbose_name = 'Histórico de Consulta'
        verbose_name_plural = 'Histórico de Consultas'
        ordering = ['-data_consulta']

    def __str__(self):
        return f"{self.get_tipo_consulta_display()}: {self.origem} -> {self.destino or 'N/A'}"
