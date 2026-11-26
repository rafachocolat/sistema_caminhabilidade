from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from django.views import View


class SairView(LoginRequiredMixin, View):
    def post(self, request):
        logout(request)
        messages.info(request, 'Sua sessão foi encerrada com segurança.')
        return redirect('contas:entrar')
