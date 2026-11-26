from django.shortcuts import render
from django.views import View

from alertas.models.alerta import Alerta, SituacaoAlerta
from mapas.services.mapa_service import MapaService


class MapaView(View):
    def get(self, request):
        tipo = request.GET.get('tipo', '')
        categoria = request.GET.get('categoria', '')

        # Se o usuário estiver autenticado, aplica as preferências padrão dele se não houver filtro na URL
        evitar_degraus = False
        precisar_rampas = False
        locais_descanso = True

        if request.user.is_authenticated and hasattr(request.user, 'perfil_acessibilidade'):
            perfil = request.user.perfil_acessibilidade
            evitar_degraus = perfil.evitar_degraus
            precisar_rampas = perfil.precisar_rampas
            locais_descanso = perfil.encontrar_locais_descanso

        marcadores = MapaService.obter_marcadores(
            tipo_alerta=tipo,
            categoria_ponto=categoria,
            evitar_degraus=evitar_degraus,
            exigir_rampas=precisar_rampas,
            exibir_locais_descanso=locais_descanso,
        )

        # Alertas recentes para a seção "Perto de você" (como na tela do Figma)
        alertas_perto = Alerta.objects.exclude(situacao=SituacaoAlerta.REMOVIDO).order_by('-atualizado_em')[:5]

        return render(request, 'mapas/mapa_geral.html', {
            'marcadores': marcadores,
            'alertas_perto': alertas_perto,
            'evitar_degraus': evitar_degraus,
            'precisar_rampas': precisar_rampas,
            'locais_descanso': locais_descanso,
        })
