from django.conf import settings
from django.db import models


class PerfilAcessibilidade(models.Model):
    usuario = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='perfil_acessibilidade'
    )
    evitar_degraus = models.BooleanField('Evitar degraus', default=False)
    precisar_rampas = models.BooleanField('Precisar de rampas', default=False)
    encontrar_locais_descanso = models.BooleanField('Encontrar locais de descanso', default=False)
    deficiencia_fisica = models.CharField('Deficiência física informada', max_length=100, blank=True)
    descricao_deficiencia = models.TextField('Descrição da necessidade específica', blank=True)
    atualizado_em = models.DateTimeField('Atualizado em', auto_now=True)

    class Meta:
        verbose_name = 'Perfil de Acessibilidade'
        verbose_name_plural = 'Perfis de Acessibilidade'

    def __str__(self):
        return f"Perfil de Acessibilidade: {self.usuario}"
