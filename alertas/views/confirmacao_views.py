from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import Http404
from django.shortcuts import redirect
from django.views import View

from alertas.exceptions import AlertaNaoEncontrado, LimiteConfirmacaoAtingido
from alertas.forms.confirmacao_form import ConfirmacaoForm
from alertas.forms.remocao_form import DenunciaForm
from alertas.services.confirmacao_service import ConfirmacaoService
from alertas.services.denuncia_service import DenunciaService


class ConfirmarAlertaView(LoginRequiredMixin, View):
    def post(self, request, alerta_id):
        form = ConfirmacaoForm(request.POST)
        if not form.is_valid():
            messages.error(request, 'Selecione a situação observada para confirmar o alerta.')
            return redirect('alertas:detalhe', alerta_id=alerta_id)

        try:
            ConfirmacaoService.confirmar(
                alerta_id=alerta_id,
                usuario=request.user,
                situacao_informada=form.cleaned_data['situacao_informada'],
                comentario=form.cleaned_data['comentario'],
            )
            messages.success(request, 'Obrigado por sua colaboração! Sua confirmação foi registrada com sucesso.')
        except AlertaNaoEncontrado as exc:
            raise Http404 from exc
        except LimiteConfirmacaoAtingido as exc:
            messages.warning(request, str(exc))

        return redirect('alertas:detalhe', alerta_id=alerta_id)


class DenunciarAlertaView(LoginRequiredMixin, View):
    def post(self, request, alerta_id):
        form = DenunciaForm(request.POST)
        if not form.is_valid():
            messages.error(request, 'Preencha o motivo da denúncia corretamente.')
            return redirect('alertas:detalhe', alerta_id=alerta_id)

        try:
            denuncia = DenunciaService.denunciar(
                alerta_id=alerta_id,
                usuario=request.user,
                motivo=form.cleaned_data['motivo'],
                comentario=form.cleaned_data['comentario'],
            )
            messages.success(
                request,
                f'Denúncia registrada com sucesso sob o protocolo {denuncia.protocolo}. A equipe analisará as informações.'
            )
        except AlertaNaoEncontrado as exc:
            raise Http404 from exc

        return redirect('alertas:detalhe', alerta_id=alerta_id)
