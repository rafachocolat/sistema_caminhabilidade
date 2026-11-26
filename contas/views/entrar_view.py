from django.contrib import messages
from django.contrib.auth import login
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views import View

from contas.exceptions import CredenciaisInvalidas
from contas.forms.login_form import LoginForm
from contas.services.usuario_service import UsuarioService


class EntrarView(View):
    def get(self, request):
        if request.user.is_authenticated:
            return redirect('mapas:geral')
        next_url = request.GET.get('next', '')
        form = LoginForm(initial={'next': next_url})
        return render(request, 'contas/login.html', {'form': form})

    def post(self, request):
        if request.user.is_authenticated:
            return redirect('mapas:geral')

        form = LoginForm(request.POST)
        if not form.is_valid():
            return render(request, 'contas/login.html', {'form': form})

        email = form.cleaned_data['email']
        senha = form.cleaned_data['senha']
        next_url = form.cleaned_data.get('next', '')

        try:
            usuario = UsuarioService.autenticar_usuario(email=email, senha=senha)
        except CredenciaisInvalidas as exc:
            form.add_error(None, str(exc))
            return render(request, 'contas/login.html', {'form': form})

        login(request, usuario)
        messages.success(request, f'Olá, {usuario.nome_completo or usuario.email}! Login realizado com sucesso.')

        if next_url and url_has_allowed_host_and_scheme(url=next_url, allowed_hosts={request.get_host()}):
            return redirect(next_url)
        return redirect('mapas:geral')
