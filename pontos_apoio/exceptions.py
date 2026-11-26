class PontoApoioException(Exception):
    """Exceção base do domínio de pontos de apoio."""
    pass


class PontoApoioNaoEncontrado(PontoApoioException):
    """Quando o ponto de apoio requisitado não foi localizado."""
    pass
