from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import Http404
from django.shortcuts import redirect, render
from django.views import View

from pontos_apoio.exceptions import PontoApoioNaoEncontrado
from pontos_apoio.forms.ponto_apoio_form import PontoApoioForm
from pontos_apoio.models.ponto_apoio import CategoriaPonto
from pontos_apoio.services.ponto_apoio_service import PontoApoioService


class PontoApoioListView(View):
    def get(self, request):
        categoria = request.GET.get('categoria', '')
        busca = request.GET.get('busca', '')
        pontos = PontoApoioService.listar_aprovados(categoria=categoria, termo_busca=busca)
        return render(request, 'pontos_apoio/ponto_lista.html', {
            'pontos': pontos,
            'categorias': CategoriaPonto.choices,
            'categoria_selecionada': categoria,
            'busca': busca,
        })


class PontoApoioCreateView(LoginRequiredMixin, View):
    def get(self, request):
        lat = request.GET.get('lat', '')
        lng = request.GET.get('lng', '')
        initial = {}
        if lat and lng:
            initial['latitude'] = lat
            initial['longitude'] = lng
        form = PontoApoioForm(initial=initial)
        return render(request, 'pontos_apoio/ponto_form.html', {'form': form})

    def post(self, request):
        form = PontoApoioForm(request.POST)
        if not form.is_valid():
            return render(request, 'pontos_apoio/ponto_form.html', {'form': form})

        ponto = PontoApoioService.criar(
            autor=request.user,
            categoria=form.cleaned_data['categoria'],
            nome=form.cleaned_data['nome'],
            latitude=form.cleaned_data['latitude'],
            longitude=form.cleaned_data['longitude'],
            endereco_referencia=form.cleaned_data['endereco_referencia'],
            descricao=form.cleaned_data['descricao'],
        )
        messages.success(request, f'Ponto de apoio "{ponto.nome}" registrado com sucesso!')
        return redirect('pontos_apoio:detalhe', ponto_id=ponto.id)


class PontoApoioDetailView(View):
    def get(self, request, ponto_id):
        try:
            ponto = PontoApoioService.obter_por_id(ponto_id)
        except PontoApoioNaoEncontrado as exc:
            raise Http404 from exc
        return render(request, 'pontos_apoio/ponto_detalhe.html', {'ponto': ponto})
