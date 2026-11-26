from django.conf import settings
from django.db import models


class AuditoriaAlerta(models.Model):
    alerta = models.ForeignKey(
        'alertas.Alerta',
        on_delete=models.CASCADE,
        related_name='auditorias'
    )
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    acao = models.CharField('Ação realizada', max_length=50)
    detalhes = models.TextField('Detalhes da alteração')
    criado_em = models.DateTimeField('Data do registro', auto_now_add=True)

    class Meta:
        verbose_name = 'Auditoria de Alerta'
        verbose_name_plural = 'Auditorias de Alertas'
        ordering = ['-criado_em']

    def __str__(self):
        return f"[{self.acao}] no alerta #{self.alerta_id} por {self.usuario or 'Sistema'}"
