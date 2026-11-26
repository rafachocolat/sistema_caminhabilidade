from contas.models.perfil import PerfilAcessibilidade


class PerfilService:
    @staticmethod
    def obter_ou_criar(usuario) -> PerfilAcessibilidade:
        """Obtém ou cria perfil de acessibilidade para o usuário informado (RF003)."""
        perfil, _ = PerfilAcessibilidade.objects.get_or_create(usuario=usuario)
        return perfil

    @staticmethod
    def atualizar(
        usuario,
        evitar_degraus: bool,
        precisar_rampas: bool,
        encontrar_locais_descanso: bool,
        deficiencia_fisica: str = '',
        descricao_deficiencia: str = '',
    ) -> PerfilAcessibilidade:
        """Atualiza preferências de acessibilidade e registra data de atualização (RF003)."""
        perfil, _ = PerfilAcessibilidade.objects.get_or_create(usuario=usuario)
        perfil.evitar_degraus = bool(evitar_degraus)
        perfil.precisar_rampas = bool(precisar_rampas)
        perfil.encontrar_locais_descanso = bool(encontrar_locais_descanso)
        perfil.deficiencia_fisica = deficiencia_fisica.strip()
        perfil.descricao_deficiencia = descricao_deficiencia.strip()
        perfil.save()
        return perfil
