from django.contrib import admin
from grupos.models import GrupoConfianca, MembroGrupo, CompartilhamentoLocalizacao, NotificacaoChegadaSaida


@admin.register(GrupoConfianca)
class GrupoConfiancaAdmin(admin.ModelAdmin):
    list_display = ('nome', 'criador', 'codigo_acesso', 'criado_em')
    search_fields = ('nome', 'codigo_acesso', 'criador__email')


@admin.register(MembroGrupo)
class MembroGrupoAdmin(admin.ModelAdmin):
    list_display = ('grupo', 'usuario', 'papel', 'status_convite', 'criado_em')
    list_filter = ('papel', 'status_convite')
    search_fields = ('grupo__nome', 'usuario__email')


@admin.register(CompartilhamentoLocalizacao)
class CompartilhamentoLocalizacaoAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'grupo', 'estado', 'permissao_concedida', 'ultima_atualizacao')
    list_filter = ('estado', 'permissao_concedida')
    search_fields = ('usuario__email', 'grupo__nome')


@admin.register(NotificacaoChegadaSaida)
class NotificacaoChegadaSaidaAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'grupo', 'local', 'evento', 'criado_em')
    list_filter = ('evento',)
    search_fields = ('usuario__email', 'mensagem')
