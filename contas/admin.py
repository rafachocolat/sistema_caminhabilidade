from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from contas.models import Usuario, PerfilAcessibilidade, LocalReferencia, HistoricoConsulta


@admin.register(Usuario)
class CustomUserAdmin(UserAdmin):
    list_display = ('email', 'nome_completo', 'is_staff', 'is_active', 'date_joined')
    search_fields = ('email', 'nome_completo')
    ordering = ('email',)
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Informações Pessoais', {'fields': ('nome_completo', 'deficiencia_fisica', 'descricao_deficiencia', 'preferencias_mobilidade')}),
        ('Permissões', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Datas Importantes', {'fields': ('last_login', 'date_joined')}),
    )


@admin.register(PerfilAcessibilidade)
class PerfilAcessibilidadeAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'evitar_degraus', 'precisar_rampas', 'encontrar_locais_descanso', 'atualizado_em')
    search_fields = ('usuario__email', 'usuario__nome_completo')


@admin.register(LocalReferencia)
class LocalReferenciaAdmin(admin.ModelAdmin):
    list_display = ('nome', 'usuario', 'tipo_local', 'latitude', 'longitude', 'criado_em')
    list_filter = ('tipo_local',)
    search_fields = ('nome', 'endereco', 'usuario__email')


@admin.register(HistoricoConsulta)
class HistoricoConsultaAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'tipo_consulta', 'origem', 'destino', 'data_consulta')
    list_filter = ('tipo_consulta',)
    search_fields = ('usuario__email', 'origem', 'destino')
