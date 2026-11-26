class AlertaException(Exception):
    """Exceção base do domínio de alertas."""
    pass


class AlertaNaoEncontrado(AlertaException):
    """Quando o alerta requisitado não existe."""
    pass


class PermissaoNegadaAlerta(AlertaException):
    """Quando o usuário tenta editar ou remover alerta de terceiros (Anti-IDOR)."""
    pass


class LimiteConfirmacaoAtingido(AlertaException):
    """Quando o usuário já enviou confirmação recente no mesmo alerta."""
    pass


class ArquivoInvalidoException(AlertaException):
    """Quando o arquivo enviado em upload não é uma imagem válida ou excede o limite."""
    pass
