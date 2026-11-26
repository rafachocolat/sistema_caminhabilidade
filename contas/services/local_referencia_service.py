from contas.exceptions import LocalReferenciaNaoEncontrado, PermissaoNegadaLocal
from contas.models.local_referencia import LocalReferencia, TipoLocal


class LocalReferenciaService:
    @staticmethod
    def listar_por_usuario(usuario):
        """Lista os locais de referência salvos pelo usuário (RF012)."""
        return LocalReferencia.objects.filter(usuario=usuario).order_by('-criado_em')

    @staticmethod
    def criar(
        usuario,
        nome: str,
        endereco: str,
        latitude: float,
        longitude: float,
        tipo_local: str = TipoLocal.OUTRO,
    ) -> LocalReferencia:
        """Cria um novo local de referência para o usuário autenticado (RF012)."""
        return LocalReferencia.objects.create(
            usuario=usuario,
            nome=nome.strip(),
            endereco=endereco.strip(),
            latitude=latitude,
            longitude=longitude,
            tipo_local=tipo_local,
        )

    @staticmethod
    def excluir(usuario, local_id: int) -> None:
        """Exclui o local de referência garantindo que pertence ao usuário (Anti-IDOR / RS003)."""
        try:
            local = LocalReferencia.objects.get(pk=local_id)
        except LocalReferencia.DoesNotExist as exc:
            raise LocalReferenciaNaoEncontrado('Local de referência não encontrado.') from exc

        if local.usuario_id != usuario.id:
            raise PermissaoNegadaLocal('Você não tem permissão para remover este local.')

        local.delete()
