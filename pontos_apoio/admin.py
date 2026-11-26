from django.contrib import admin
from pontos_apoio.models import PontoApoio


@admin.register(PontoApoio)
class PontoApoioAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'categoria', 'endereco_referencia', 'status_moderacao', 'autor', 'criado_em')
    list_filter = ('categoria', 'status_moderacao')
    search_fields = ('nome', 'endereco_referencia', 'descricao')
    actions = ['aprovar_pontos', 'rejeitar_pontos']

    @admin.action(description='Aprovar pontos selecionados')
    def aprovar_pontos(self, request, queryset):
        queryset.update(status_moderacao='APROVADO')

    @admin.action(description='Rejeitar pontos selecionados')
    def rejeitar_pontos(self, request, queryset):
        queryset.update(status_moderacao='REJEITADO')
