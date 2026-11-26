from django.contrib import admin
from alertas.models import Alerta, ConfirmacaoAlerta, DenunciaAlerta, AuditoriaAlerta


@admin.register(Alerta)
class AlertaAdmin(admin.ModelAdmin):
    list_display = ('id', 'tipo', 'endereco_referencia', 'situacao', 'autor', 'criado_em', 'atualizado_em')
    list_filter = ('situacao', 'tipo')
    search_fields = ('endereco_referencia', 'descricao', 'autor__email')
    readonly_fields = ('criado_em', 'atualizado_em')


@admin.register(ConfirmacaoAlerta)
class ConfirmacaoAlertaAdmin(admin.ModelAdmin):
    list_display = ('id', 'alerta', 'usuario', 'situacao_informada', 'criado_em')
    list_filter = ('situacao_informada',)
    search_fields = ('alerta__endereco_referencia', 'usuario__email')


@admin.register(DenunciaAlerta)
class DenunciaAlertaAdmin(admin.ModelAdmin):
    list_display = ('protocolo', 'alerta', 'usuario', 'motivo', 'resolvida', 'criado_em')
    list_filter = ('motivo', 'resolvida')
    search_fields = ('protocolo', 'alerta__endereco_referencia', 'usuario__email')


@admin.register(AuditoriaAlerta)
class AuditoriaAlertaAdmin(admin.ModelAdmin):
    list_display = ('id', 'alerta', 'usuario', 'acao', 'criado_em')
    list_filter = ('acao',)
    search_fields = ('alerta__id', 'detalhes', 'usuario__email')
