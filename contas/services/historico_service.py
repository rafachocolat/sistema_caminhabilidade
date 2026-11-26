from contas.models.historico_consulta import HistoricoConsulta, TipoConsulta


class HistoricoService:
    @staticmethod
    def listar_por_usuario(usuario):
        """Lista consultas anteriores realizadas pelo usuário (RF017)."""
        return HistoricoConsulta.objects.filter(usuario=usuario).order_by('-data_consulta')

    @staticmethod
    def registrar(
        usuario,
        tipo_consulta: str,
        origem: str,
        destino: str = '',
        filtros_aplicados: str = '',
    ) -> HistoricoConsulta:
        """Salva uma nova consulta no histórico (RF017)."""
        return HistoricoConsulta.objects.create(
            usuario=usuario,
            tipo_consulta=tipo_consulta,
            origem=origem.strip(),
            destino=destino.strip(),
            filtros_aplicados=filtros_aplicados.strip(),
        )

    @staticmethod
    def limpar_historico(usuario) -> int:
        """Limpa o histórico de consultas do usuário (RF017 / RS014 LGPD)."""
        count, _ = HistoricoConsulta.objects.filter(usuario=usuario).delete()
        return count
