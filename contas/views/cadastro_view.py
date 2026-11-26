from django.contrib import messages
from django.contrib.auth import login
from django.shortcuts import redirect, render
from django.views import View

from contas.exceptions import ContasException
from contas.forms.cadastro_form import CadastroForm
from contas.services.usuario_service import UsuarioService


class CadastroView(View):
    def get(self, request):
        if request.user.is_authenticated:
            return redirect('mapas:geral')
        form = CadastroForm()
        return render(request, 'contas/cadastro.html', {'form': form})

    def post(self, request):
        if request.user.is_authenticated:
            return redirect('mapas:geral')

        form = CadastroForm(request.POST)
        if not form.is_valid():
            return render(request, 'contas/cadastro.html', {'form': form})

        try:
            usuario = UsuarioService.criar_usuario(**form.cleaned_data)
        except ContasException as exc:
            form.add_error(None, str(exc))
            return render(request, 'contas/cadastro.html', {'form': form})

        # Login automático após cadastro e redirecionamento para o mapa geral
        login(request, usuario)
        messages.success(request, f'Bem-vindo(a), {usuario.nome_completo}! Sua conta foi criada com sucesso.')
        return redirect('mapas:geral')
