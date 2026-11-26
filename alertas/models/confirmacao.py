from django.conf import settings
from django.db import models


class StatusConfirmacao(models.TextChoices):
    CONTINUA = 'CONTINUA', 'Problema continua existindo'
    CORRIGIDO = 'CORRIGIDO', 'Problema foi corrigido'
    DESATUALIZADO = 'DESATUALIZADO', 'Informação desatualizada'


class ConfirmacaoAlerta(models.Model):
    alerta = models.ForeignKey(
        'alertas.Alerta',
        on_delete=models.CASCADE,
        related_name='confirmacoes'
    )
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='confirmacoes_alerta'
    )
    situacao_informada = models.CharField(
        'Situação informada',
        max_length=20,
        choices=StatusConfirmacao.choices
    )
    comentario = models.TextField('Comentário', blank=True)
    criado_em = models.DateTimeField('Data da confirmação', auto_now_add=True)

    class Meta:
        verbose_name = 'Confirmação de Alerta'
        verbose_name_plural = 'Confirmações de Alertas'
        ordering = ['-criado_em']

    def __str__(self):
        return f"{self.usuario} confirmou {self.get_situacao_informada_display()} no alerta #{self.alerta_id}"
