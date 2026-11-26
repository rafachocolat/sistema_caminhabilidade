from django.contrib.auth import authenticate, get_user_model
from django.db import transaction

from contas.exceptions import CredenciaisInvalidas, EmailJaCadastrado, SenhaNaoConfere, UsuarioNaoEncontrado
from contas.models.perfil import PerfilAcessibilidade

Usuario = get_user_model()


class UsuarioService:
    @staticmethod
    def criar_usuario(
        nome_completo: str,
        email: str,
        senha: str,
        confirmar_senha: str,
        deficiencia_fisica: str = '',
        descricao_deficiencia: str = '',
        evitar_degraus: bool = False,
        precisar_rampas: bool = False,
        encontrar_locais_descanso: bool = False,
    ) -> Usuario:
        """Cria um novo usuário e seu perfil de acessibilidade de forma atômica (RF001 / RNF005)."""
        email_limpo = email.strip().lower()
        nome_limpo = nome_completo.strip()

        if senha != confirmar_senha:
            raise SenhaNaoConfere('A confirmação de senha não confere.')

        if Usuario.objects.filter(email=email_limpo).exists():
            raise EmailJaCadastrado('Este e-mail já está em uso.')

        # Username único gerado a partir do e-mail
        username = email_limpo.split('@')[0]
        base_username = username
        counter = 1
        while Usuario.objects.filter(username=username).exists():
            username = f"{base_username}_{counter}"
            counter += 1

        with transaction.atomic():
            usuario = Usuario.objects.create_user(
                username=username,
                email=email_limpo,
                password=senha,
                nome_completo=nome_limpo,
                deficiencia_fisica=deficiencia_fisica.strip(),
                descricao_deficiencia=descricao_deficiencia.strip(),
            )

            PerfilAcessibilidade.objects.create(
                usuario=usuario,
                evitar_degraus=evitar_degraus,
                precisar_rampas=precisar_rampas,
                encontrar_locais_descanso=encontrar_locais_descanso,
                deficiencia_fisica=deficiencia_fisica.strip(),
                descricao_deficiencia=descricao_deficiencia.strip(),
            )

        return usuario

    @staticmethod
    def autenticar_usuario(email: str, senha: str) -> Usuario:
        """Valida credenciais do usuário com proteção contra respostas que enumeram e-mails (RF002 / RS001)."""
        email_limpo = email.strip().lower()
        usuario = authenticate(username=email_limpo, password=senha)
        if usuario is None or not usuario.is_active:
            raise CredenciaisInvalidas('E-mail ou senha incorretos.')
        return usuario

    @staticmethod
    def obter_por_id(usuario_id: int) -> Usuario:
        """Obtém usuário por id."""
        try:
            return Usuario.objects.get(pk=usuario_id)
        except Usuario.DoesNotExist as exc:
            raise UsuarioNaoEncontrado('Usuário não encontrado.') from exc
