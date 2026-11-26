from django.conf import settings
from django.db import models


class TipoEvento(models.TextChoices):
    CHEGADA = 'CHEGADA', 'Chegada ao local de referência'
    SAIDA = 'SAIDA', 'Saída do local de referência'


class NotificacaoChegadaSaida(models.Model):
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='notificacoes_disparadas'
    )
    grupo = models.ForeignKey(
        'grupos.GrupoConfianca',
        on_delete=models.CASCADE,
        related_name='notificacoes_recebidas'
    )
    local = models.ForeignKey(
        'contas.LocalReferencia',
        on_delete=models.CASCADE,
        related_name='notificacoes_vinculadas'
    )
    evento = models.CharField('Evento', max_length=20, choices=TipoEvento.choices)
    mensagem = models.CharField('Mensagem da notificação', max_length=255)
    criado_em = models.DateTimeField('Data e hora', auto_now_add=True)

    class Meta:
        verbose_name = 'Notificação de Chegada/Saída'
        verbose_name_plural = 'Notificações de Chegada/Saída'
        ordering = ['-criado_em']

    def __str__(self):
        return f"[{self.get_evento_display()}] {self.usuario.nome_completo}: {self.mensagem}"
