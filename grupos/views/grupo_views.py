from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import Http404
from django.shortcuts import redirect, render
from django.views import View

from grupos.exceptions import ConviteInvalido, GrupoNaoEncontrado, PermissaoNegadaGrupo
from grupos.forms.grupo_forms import (
    GrupoForm,
    ConvidarMembroForm,
    EntrarPorCodigoForm,
    CompartilhamentoForm,
    DispararNotificacaoForm,
)
from grupos.services.grupo_service import GrupoService
from grupos.services.localizacao_service import LocalizacaoService
from grupos.services.notificacao_service import NotificacaoService


class GrupoListView(LoginRequiredMixin, View):
    def get(self, request):
        grupos = GrupoService.listar_grupos_do_usuario(request.user)
        form_novo = GrupoForm()
        form_codigo = EntrarPorCodigoForm()
        return render(request, 'grupos/grupo_lista.html', {
            'grupos': grupos,
            'form_novo': form_novo,
            'form_codigo': form_codigo,
        })


class GrupoCreateView(LoginRequiredMixin, View):
    def post(self, request):
        form = GrupoForm(request.POST)
        if not form.is_valid():
            grupos = GrupoService.listar_grupos_do_usuario(request.user)
            form_codigo = EntrarPorCodigoForm()
            return render(request, 'grupos/grupo_lista.html', {
                'grupos': grupos,
                'form_novo': form,
                'form_codigo': form_codigo,
            })

        grupo = GrupoService.criar_grupo(
            criador=request.user,
            nome=form.cleaned_data['nome'],
            descricao=form.cleaned_data['descricao'],
        )
        messages.success(request, f'Grupo "{grupo.nome}" criado com sucesso! Código de convite: {grupo.codigo_acesso}')
        return redirect('grupos:detalhe', grupo_id=grupo.id)


class GrupoEntrarCodigoView(LoginRequiredMixin, View):
    def post(self, request):
        form = EntrarPorCodigoForm(request.POST)
        if not form.is_valid():
            messages.error(request, 'Informe o código do grupo.')
            return redirect('grupos:lista')

        try:
            grupo = GrupoService.aceitar_convite_por_codigo(
                codigo=form.cleaned_data['codigo'],
                usuario=request.user,
            )
            messages.success(request, f'Você entrou no grupo "{grupo.nome}"!')
            return redirect('grupos:detalhe', grupo_id=grupo.id)
        except ConviteInvalido as exc:
            messages.error(request, str(exc))
            return redirect('grupos:lista')


class GrupoDetailView(LoginRequiredMixin, View):
    def get(self, request, grupo_id):
        try:
            grupo = GrupoService.obter_grupo_para_membro(grupo_id, request.user)
        except (GrupoNaoEncontrado, PermissaoNegadaGrupo) as exc:
            raise Http404 from exc

        membros = grupo.membros.select_related('usuario').all()
        localizacoes = LocalizacaoService.listar_localizacoes_ativas(grupo_id, request.user)
        notificacoes = NotificacaoService.listar_notificacoes_do_grupo(grupo_id, request.user)

        form_convite = ConvidarMembroForm()
        form_compartilhamento = CompartilhamentoForm()
        form_notificacao = DispararNotificacaoForm(usuario=request.user)

        return render(request, 'grupos/grupo_detalhe.html', {
            'grupo': grupo,
            'membros': membros,
            'localizacoes': localizacoes,
            'notificacoes': notificacoes,
            'form_convite': form_convite,
            'form_compartilhamento': form_compartilhamento,
            'form_notificacao': form_notificacao,
        })


class GrupoConvidarView(LoginRequiredMixin, View):
    def post(self, request, grupo_id):
        form = ConvidarMembroForm(request.POST)
        if not form.is_valid():
            messages.error(request, 'Informe um e-mail válido para o convite.')
            return redirect('grupos:detalhe', grupo_id=grupo_id)

        try:
            membro = GrupoService.convidar_por_email(
                grupo_id=grupo_id,
                usuario_solicitante=request.user,
                email_convidado=form.cleaned_data['email'],
            )
            messages.success(request, f'Convite enviado para {membro.usuario.email}.')
        except (GrupoNaoEncontrado, PermissaoNegadaGrupo, ConviteInvalido) as exc:
            messages.error(request, str(exc))

        return redirect('grupos:detalhe', grupo_id=grupo_id)


class CompartilhamentoUpdateView(LoginRequiredMixin, View):
    def post(self, request, grupo_id):
        form = CompartilhamentoForm(request.POST)
        if not form.is_valid():
            messages.error(request, 'Erro ao atualizar compartilhamento.')
            return redirect('grupos:detalhe', grupo_id=grupo_id)

        try:
            LocalizacaoService.atualizar_compartilhamento(
                usuario=request.user,
                grupo_id=grupo_id,
                estado=form.cleaned_data['estado'],
                latitude=form.cleaned_data.get('latitude'),
                longitude=form.cleaned_data.get('longitude'),
            )
            messages.success(request, f"Status do compartilhamento atualizado para {form.cleaned_data['estado']}.")
        except (GrupoNaoEncontrado, PermissaoNegadaGrupo) as exc:
            raise Http404 from exc

        return redirect('grupos:detalhe', grupo_id=grupo_id)


class DispararNotificacaoView(LoginRequiredMixin, View):
    def post(self, request, grupo_id):
        form = DispararNotificacaoForm(request.POST, usuario=request.user)
        if not form.is_valid():
            messages.error(request, 'Selecione um local e o tipo de evento.')
            return redirect('grupos:detalhe', grupo_id=grupo_id)

        try:
            notificacao = NotificacaoService.disparar_notificacao(
                usuario=request.user,
                grupo_id=grupo_id,
                local_id=form.cleaned_data['local'].id,
                evento=form.cleaned_data['evento'],
            )
            messages.success(request, f'Notificação enviada: "{notificacao.mensagem}"')
        except (GrupoNaoEncontrado, PermissaoNegadaGrupo) as exc:
            raise Http404 from exc

        return redirect('grupos:detalhe', grupo_id=grupo_id)
