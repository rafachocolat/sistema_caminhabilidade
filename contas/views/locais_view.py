from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import Http404
from django.shortcuts import redirect, render
from django.views import View

from contas.exceptions import LocalReferenciaNaoEncontrado, PermissaoNegadaLocal
from contas.forms.local_referencia_form import LocalReferenciaForm
from contas.services.local_referencia_service import LocalReferenciaService


class LocalReferenciaListView(LoginRequiredMixin, View):
    def get(self, request):
        locais = LocalReferenciaService.listar_por_usuario(request.user)
        form = LocalReferenciaForm()
        return render(request, 'contas/locais_referencia.html', {
            'locais': locais,
            'form': form,
        })


class LocalReferenciaCreateView(LoginRequiredMixin, View):
    def post(self, request):
        form = LocalReferenciaForm(request.POST)
        if not form.is_valid():
            locais = LocalReferenciaService.listar_por_usuario(request.user)
            return render(request, 'contas/locais_referencia.html', {
                'locais': locais,
                'form': form,
            })

        LocalReferenciaService.criar(
            usuario=request.user,
            nome=form.cleaned_data['nome'],
            endereco=form.cleaned_data['endereco'],
            latitude=form.cleaned_data['latitude'],
            longitude=form.cleaned_data['longitude'],
            tipo_local=form.cleaned_data['tipo_local'],
        )
        messages.success(request, 'Local de referência adicionado com sucesso.')
        return redirect('contas:locais_listar')


class LocalReferenciaDeleteView(LoginRequiredMixin, View):
    def post(self, request, local_id):
        try:
            LocalReferenciaService.excluir(usuario=request.user, local_id=local_id)
            messages.success(request, 'Local de referência removido.')
        except (LocalReferenciaNaoEncontrado, PermissaoNegadaLocal) as exc:
            raise Http404 from exc
        return redirect('contas:locais_listar')
