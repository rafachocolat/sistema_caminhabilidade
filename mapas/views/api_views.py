from django.http import JsonResponse
from django.views import View

from mapas.services.mapa_service import MapaService


class MapaMarcadoresApiView(View):
    def get(self, request):
        tipo_alerta = request.GET.get('tipo', '')
        categoria_ponto = request.GET.get('categoria', '')
        evitar_degraus = request.GET.get('evitar_degraus') == '1'
        exigir_rampas = request.GET.get('exigir_rampas') == '1'
        evitar_obstaculos = request.GET.get('evitar_obstaculos') == '1'
        exibir_locais_descanso = request.GET.get('locais_descanso', '1') == '1'

        marcadores = MapaService.obter_marcadores(
            tipo_alerta=tipo_alerta,
            categoria_ponto=categoria_ponto,
            evitar_degraus=evitar_degraus,
            exigir_rampas=exigir_rampas,
            evitar_obstaculos=evitar_obstaculos,
            exibir_locais_descanso=exibir_locais_descanso,
        )

        return JsonResponse({'status': 'ok', 'total': len(marcadores), 'marcadores': marcadores})
