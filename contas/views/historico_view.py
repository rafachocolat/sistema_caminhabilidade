from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect, render
from django.views import View

from contas.services.historico_service import HistoricoService


class HistoricoConsultaListView(LoginRequiredMixin, View):
    def get(self, request):
        historico = HistoricoService.listar_por_usuario(request.user)
        return render(request, 'contas/historico_consultas.html', {'historico': historico})


class HistoricoLimparView(LoginRequiredMixin, View):
    def post(self, request):
        total = HistoricoService.limpar_historico(request.user)
        messages.success(request, f'Seu histórico foi limpo com sucesso ({total} registro(s) excluído(s)).')
        return redirect('contas:historico')
