from alertas.models.alerta import Alerta, SituacaoAlerta
from pontos_apoio.models.ponto_apoio import PontoApoio, StatusModeracao


class MapaService:
    @staticmethod
    def obter_marcadores(
        tipo_alerta: str = '',
        categoria_ponto: str = '',
        evitar_degraus: bool = False,
        exigir_rampas: bool = False,
        evitar_obstaculos: bool = False,
        exibir_locais_descanso: bool = True,
    ):
        """Retorna marcadores de alertas e pontos de apoio formatados para Leaflet e mapa (RF004 / RF014)."""
        # Consulta alertas ativos
        alertas_qs = Alerta.objects.exclude(situacao=SituacaoAlerta.REMOVIDO)
        if tipo_alerta:
            alertas_qs = alertas_qs.filter(tipo=tipo_alerta)

        # Consulta pontos de apoio aprovados
        pontos_qs = PontoApoio.objects.filter(status_moderacao=StatusModeracao.APROVADO)
        if categoria_ponto:
            pontos_qs = pontos_qs.filter(categoria=categoria_ponto)

        marcadores = []

        # Formata alertas
        for a in alertas_qs:
            # Filtros de acessibilidade aplicáveis
            if evitar_degraus and a.tipo == 'DEGRAU':
                pass  # Destacado
            if exigir_rampas and a.tipo == 'AUSENCIA_RAMPA':
                pass
            if evitar_obstaculos and a.tipo in ('OBSTACULO', 'BURACO', 'CALCADA_QUEBRADA'):
                pass

            cor = '#D97706' if a.situacao == SituacaoAlerta.ATIVO else '#059669'
            if a.tipo in ('BURACO', 'AUSENCIA_RAMPA', 'DEGRAU'):
                cor = '#DC2626'

            marcadores.append({
                'id': a.id,
                'tipo_item': 'alerta',
                'titulo': a.get_tipo_display(),
                'subtitulo': a.endereco_referencia or 'Ponto marcado no mapa',
                'descricao': a.descricao,
                'latitude': float(a.latitude),
                'longitude': float(a.longitude),
                'situacao': a.get_situacao_display(),
                'cor': cor,
                'idade': a.idade_formatada,
                'url_detalhe': f"/alertas/{a.id}/",
            })

        # Formata pontos de apoio
        if exibir_locais_descanso:
            for p in pontos_qs:
                marcadores.append({
                    'id': p.id,
                    'tipo_item': 'ponto_apoio',
                    'titulo': p.nome,
                    'subtitulo': p.get_categoria_display(),
                    'descricao': p.descricao or p.endereco_referencia,
                    'latitude': float(p.latitude),
                    'longitude': float(p.longitude),
                    'situacao': 'Aprovado',
                    'cor': '#0D4739',
                    'idade': 'Ponto verificado',
                    'url_detalhe': f"/pontos-apoio/{p.id}/",
                })

        return marcadores
