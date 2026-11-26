import uuid
from django.conf import settings
from django.db import models


class MotivoDenuncia(models.TextChoices):
    FALSO = 'FALSO', 'Alerta falso ou inexistente'
    DUPLICADO = 'DUPLICADO', 'Alerta duplicado'
    OFENSIVO = 'OFENSIVO', 'Conteúdo impróprio ou ofensivo'
    DESATUALIZADO = 'DESATUALIZADO', 'Informação incorreta ou desatualizada'
    OUTRO = 'OUTRO', 'Outro motivo'


class DenunciaAlerta(models.Model):
    alerta = models.ForeignKey(
        'alertas.Alerta',
        on_delete=models.CASCADE,
        related_name='denuncias'
    )
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='denuncias_feitas'
    )
    motivo = models.CharField(
        'Motivo da denúncia',
        max_length=20,
        choices=MotivoDenuncia.choices
    )
    comentario = models.TextField('Comentário detalhado', blank=True)
    protocolo = models.CharField('Protocolo', max_length=36, unique=True, editable=False)
    resolvida = models.BooleanField('Resolvida', default=False)
    criado_em = models.DateTimeField('Data da denúncia', auto_now_add=True)

    class Meta:
        verbose_name = 'Denúncia de Alerta'
        verbose_name_plural = 'Denúncias de Alertas'
        ordering = ['-criado_em']

    def save(self, *args, **kwargs):
        if not self.protocolo:
            self.protocolo = f"DEN-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Protocolo {self.protocolo} - {self.get_motivo_display()}"
