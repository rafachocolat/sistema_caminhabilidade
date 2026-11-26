from django.shortcuts import render
from django.views import View

from mapas.forms.trajeto_form import ConsultaTrajetoForm
from mapas.services.rota_service import RotaService


class TrajetoView(View):
    def get(self, request):
        form = ConsultaTrajetoForm(request.GET or None)
        resultado = None

        if form.is_valid():
            resultado = RotaService.calcular_trajeto(
                origem=form.cleaned_data['origem'],
                destino=form.cleaned_data['destino'],
                evitar_degraus=form.cleaned_data['evitar_degraus'],
                exigir_rampas=form.cleaned_data['exigir_rampas'],
                evitar_obstaculos=form.cleaned_data['evitar_obstaculos'],
                exibir_locais_descanso=form.cleaned_data['exibir_locais_descanso'],
                usuario=request.user,
            )

        return render(request, 'mapas/consulta_trajeto.html', {
            'form': form,
            'resultado': resultado,
        })
