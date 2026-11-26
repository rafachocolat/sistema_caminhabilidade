class GrupoException(Exception):
    """Exceção base do domínio de grupos de confiança."""
    pass


class GrupoNaoEncontrado(GrupoException):
    """Quando o grupo requisitado não foi localizado."""
    pass


class PermissaoNegadaGrupo(GrupoException):
    """Quando o usuário não tem autorização no grupo."""
    pass


class ConviteInvalido(GrupoException):
    """Quando o código ou convite é inválido ou expirado."""
    pass
