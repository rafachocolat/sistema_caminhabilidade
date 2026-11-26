from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import Http404
from django.shortcuts import redirect, render
from django.views import View

from alertas.exceptions import AlertaNaoEncontrado, PermissaoNegadaAlerta
from alertas.forms.alerta_form import AlertaForm
from alertas.forms.confirmacao_form import ConfirmacaoForm
from alertas.forms.remocao_form import RemocaoForm, DenunciaForm
from alertas.models.alerta import TipoIrregularidade, SituacaoAlerta
from alertas.services.alerta_service import AlertaService


class AlertaListView(View):
    def get(self, request):
        tipo = request.GET.get('tipo', '')
        situacao = request.GET.get('situacao', '')
        busca = request.GET.get('busca', '')

        alertas = AlertaService.listar_alertas(tipo=tipo, situacao=situacao, termo_busca=busca)

        return render(request, 'alertas/alerta_lista.html', {
            'alertas': alertas,
            'tipos': TipoIrregularidade.choices,
            'situacoes': SituacaoAlerta.choices,
            'tipo_selecionado': tipo,
            'situacao_selecionada': situacao,
            'busca': busca,
        })


class AlertaCreateView(LoginRequiredMixin, View):
    def get(self, request):
        lat = request.GET.get('lat', '')
        lng = request.GET.get('lng', '')
        initial = {}
        if lat and lng:
            initial['latitude'] = lat
            initial['longitude'] = lng
        form = AlertaForm(initial=initial)
        return render(request, 'alertas/alerta_form.html', {
            'form': form,
            'titulo': 'Cadastrar Alerta de Irregularidade',
            'botao_texto': 'Registrar Alerta',
        })

    def post(self, request):
        form = AlertaForm(request.POST, request.FILES)
        if not form.is_valid():
            return render(request, 'alertas/alerta_form.html', {
                'form': form,
                'titulo': 'Cadastrar Alerta de Irregularidade',
                'botao_texto': 'Registrar Alerta',
            })

        alerta = AlertaService.criar(
            autor=request.user,
            tipo=form.cleaned_data['tipo'],
            latitude=form.cleaned_data['latitude'],
            longitude=form.cleaned_data['longitude'],
            endereco_referencia=form.cleaned_data['endereco_referencia'],
            descricao=form.cleaned_data['descricao'],
            foto=form.cleaned_data.get('foto'),
        )
        messages.success(request, 'Alerta de irregularidade cadastrado com sucesso! A comunidade agradece.')
        return redirect('alertas:detalhe', alerta_id=alerta.id)


class AlertaDetailView(View):
    def get(self, request, alerta_id):
        try:
            alerta = AlertaService.obter_por_id(alerta_id)
        except AlertaNaoEncontrado as exc:
            raise Http404 from exc

        confirmacoes = alerta.confirmacoes.all()[:10]
        form_confirmacao = ConfirmacaoForm()
        form_denuncia = DenunciaForm()
        form_remocao = RemocaoForm()

        # Verifica se o usuário atual é autor ou staff
        pode_editar = request.user.is_authenticated and (alerta.autor_id == request.user.id or request.user.is_staff)

        return render(request, 'alertas/alerta_detalhe.html', {
            'alerta': alerta,
            'confirmacoes': confirmacoes,
            'form_confirmacao': form_confirmacao,
            'form_denuncia': form_denuncia,
            'form_remocao': form_remocao,
            'pode_editar': pode_editar,
        })


class AlertaUpdateView(LoginRequiredMixin, View):
    def get(self, request, alerta_id):
        try:
            alerta = AlertaService.obter_para_edicao(alerta_id, request.user)
        except AlertaNaoEncontrado as exc:
            raise Http404 from exc
        except PermissaoNegadaAlerta as exc:
            messages.error(request, str(exc))
            return redirect('alertas:detalhe', alerta_id=alerta_id)

        form = AlertaForm(initial={
            'tipo': alerta.tipo,
            'endereco_referencia': alerta.endereco_referencia,
            'latitude': alerta.latitude,
            'longitude': alerta.longitude,
            'descricao': alerta.descricao,
        })
        return render(request, 'alertas/alerta_form.html', {
            'form': form,
            'alerta': alerta,
            'titulo': 'Editar Alerta de Irregularidade',
            'botao_texto': 'Salvar Alterações',
        })

    def post(self, request, alerta_id):
        form = AlertaForm(request.POST, request.FILES)
        if not form.is_valid():
            return render(request, 'alertas/alerta_form.html', {
                'form': form,
                'titulo': 'Editar Alerta de Irregularidade',
                'botao_texto': 'Salvar Alterações',
            })

        try:
            alerta = AlertaService.editar(
                alerta_id=alerta_id,
                usuario=request.user,
                tipo=form.cleaned_data['tipo'],
                endereco_referencia=form.cleaned_data['endereco_referencia'],
                descricao=form.cleaned_data['descricao'],
                foto=form.cleaned_data.get('foto'),
            )
            messages.success(request, 'Alerta atualizado com sucesso.')
            return redirect('alertas:detalhe', alerta_id=alerta.id)
        except AlertaNaoEncontrado as exc:
            raise Http404 from exc
        except PermissaoNegadaAlerta as exc:
            messages.error(request, str(exc))
            return redirect('alertas:detalhe', alerta_id=alerta_id)


class AlertaRemoverView(LoginRequiredMixin, View):
    def post(self, request, alerta_id):
        form = RemocaoForm(request.POST)
        if not form.is_valid():
            messages.error(request, 'Informe um motivo válido para a remoção do alerta.')
            return redirect('alertas:detalhe', alerta_id=alerta_id)

        try:
            AlertaService.solicitar_remocao(
                alerta_id=alerta_id,
                usuario=request.user,
                motivo=form.cleaned_data['motivo']
            )
            messages.success(request, 'Solicitação de remoção processada com sucesso.')
            return redirect('alertas:lista')
        except AlertaNaoEncontrado as exc:
            raise Http404 from exc
        except PermissaoNegadaAlerta as exc:
            messages.error(request, str(exc))
            return redirect('alertas:detalhe', alerta_id=alerta_id)
