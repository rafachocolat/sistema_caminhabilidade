from django.contrib.auth import get_user_model
from django.db import transaction

from grupos.exceptions import ConviteInvalido, GrupoNaoEncontrado, PermissaoNegadaGrupo
from grupos.models.grupo import GrupoConfianca
from grupos.models.membro import MembroGrupo, PapelMembro, StatusConvite

Usuario = get_user_model()


class GrupoService:
    @staticmethod
    def listar_grupos_do_usuario(usuario):
        """Lista os grupos aos quais o usuário pertence ou foi convidado (RF010)."""
        return GrupoConfianca.objects.filter(membros__usuario=usuario).distinct().order_by('-criado_em')

    @staticmethod
    def obter_grupo_para_membro(grupo_id: int, usuario) -> GrupoConfianca:
        """Obtém grupo verificando se o usuário é participante ativo (Anti-IDOR / RS003)."""
        try:
            grupo = GrupoConfianca.objects.prefetch_related('membros__usuario').get(pk=grupo_id)
        except GrupoConfianca.DoesNotExist as exc:
            raise GrupoNaoEncontrado('Grupo não encontrado.') from exc

        pertence = grupo.membros.filter(usuario=usuario, status_convite=StatusConvite.ACEITO).exists()
        if not pertence and grupo.criador_id != usuario.id and not usuario.is_staff:
            raise PermissaoNegadaGrupo('Você não tem permissão para acessar este grupo de confiança.')

        return grupo

    @staticmethod
    def criar_grupo(criador, nome: str, descricao: str = '') -> GrupoConfianca:
        """Cria novo grupo e adiciona o criador como administrador de forma atômica (RF010 / RNF005)."""
        with transaction.atomic():
            grupo = GrupoConfianca.objects.create(
                criador=criador,
                nome=nome.strip(),
                descricao=descricao.strip(),
            )
            MembroGrupo.objects.create(
                grupo=grupo,
                usuario=criador,
                papel=PapelMembro.CRIADOR,
                status_convite=StatusConvite.ACEITO,
            )
        return grupo

    @staticmethod
    def convidar_por_email(grupo_id: int, usuario_solicitante, email_convidado: str) -> MembroGrupo:
        """Convida pessoa para o grupo pelo e-mail (RF010)."""
        grupo = GrupoService.obter_grupo_para_membro(grupo_id, usuario_solicitante)

        email_limpo = email_convidado.strip().lower()
        try:
            convidado = Usuario.objects.get(email=email_limpo)
        except Usuario.DoesNotExist as exc:
            raise ConviteInvalido('Não encontramos um usuário cadastrado com este e-mail.') from exc

        membro, criado = MembroGrupo.objects.get_or_create(
            grupo=grupo,
            usuario=convidado,
            defaults={'papel': PapelMembro.MEMBRO, 'status_convite': StatusConvite.PENDENTE}
        )
        if not criado and membro.status_convite == StatusConvite.RECUSADO:
            membro.status_convite = StatusConvite.PENDENTE
            membro.save(update_fields=['status_convite'])

        return membro

    @staticmethod
    def aceitar_convite_por_codigo(codigo: str, usuario) -> GrupoConfianca:
        """Permite entrar no grupo usando o código de convite (RF010)."""
        try:
            grupo = GrupoConfianca.objects.get(codigo_acesso=codigo.strip().upper())
        except GrupoConfianca.DoesNotExist as exc:
            raise ConviteInvalido('Código de grupo inválido.') from exc

        membro, _ = MembroGrupo.objects.get_or_create(
            grupo=grupo,
            usuario=usuario,
            defaults={'papel': PapelMembro.MEMBRO, 'status_convite': StatusConvite.ACEITO}
        )
        if membro.status_convite != StatusConvite.ACEITO:
            membro.status_convite = StatusConvite.ACEITO
            membro.save(update_fields=['status_convite'])

        return grupo
