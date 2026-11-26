class ContasException(Exception):
    """Exceção base do domínio de contas."""
    pass


class EmailJaCadastrado(ContasException):
    """Quando o e-mail informado já existe no sistema."""
    pass


class CredenciaisInvalidas(ContasException):
    """Quando as credenciais de login estão incorretas ou conta inativa."""
    pass


class SenhaNaoConfere(ContasException):
    """Quando a senha e a confirmação de senha não coincidem."""
    pass


class UsuarioNaoEncontrado(ContasException):
    """Quando o usuário requisitado não foi localizado."""
    pass


class LocalReferenciaNaoEncontrado(ContasException):
    """Quando o local de referência não foi encontrado."""
    pass


class PermissaoNegadaLocal(ContasException):
    """Quando o usuário tenta acessar ou excluir local de outro usuário (anti-IDOR)."""
    pass
