from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect, render
from django.views import View

from contas.forms.perfil_form import PerfilForm
from contas.services.perfil_service import PerfilService


class PerfilView(LoginRequiredMixin, View):
    def get(self, request):
        perfil = PerfilService.obter_ou_criar(request.user)
        form = PerfilForm(initial={
            'evitar_degraus': perfil.evitar_degraus,
            'precisar_rampas': perfil.precisar_rampas,
            'encontrar_locais_descanso': perfil.encontrar_locais_descanso,
            'deficiencia_fisica': perfil.deficiencia_fisica or 'nao_informar',
            'descricao_deficiencia': perfil.descricao_deficiencia,
        })
        return render(request, 'contas/perfil.html', {
            'form': form,
            'perfil': perfil,
        })

    def post(self, request):
        form = PerfilForm(request.POST)
        if not form.is_valid():
            return render(request, 'contas/perfil.html', {'form': form})

        PerfilService.atualizar(
            usuario=request.user,
            evitar_degraus=form.cleaned_data['evitar_degraus'],
            precisar_rampas=form.cleaned_data['precisar_rampas'],
            encontrar_locais_descanso=form.cleaned_data['encontrar_locais_descanso'],
            deficiencia_fisica=form.cleaned_data['deficiencia_fisica'],
            descricao_deficiencia=form.cleaned_data['descricao_deficiencia'],
        )
        messages.success(request, 'Suas preferências de acessibilidade foram atualizadas com sucesso.')
        return redirect('contas:perfil')
