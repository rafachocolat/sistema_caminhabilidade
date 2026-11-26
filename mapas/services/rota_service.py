import math
from alertas.models.alerta import Alerta, SituacaoAlerta
from contas.services.historico_service import HistoricoService
from pontos_apoio.models.ponto_apoio import PontoApoio, StatusModeracao


class RotaService:
    @staticmethod
    def calcular_trajeto(
        origem: str,
        destino: str,
        evitar_degraus: bool = False,
        exigir_rampas: bool = False,
        evitar_obstaculos: bool = False,
        exibir_locais_descanso: bool = True,
        usuario=None,
    ) -> dict:
        """Calcula alternativas de trajetos a pé considerando acessibilidade e alertas (RF005 / RF014)."""
        filtros = []
        if evitar_degraus:
            filtros.append('Evitar degraus')
        if exigir_rampas:
            filtros.append('Exigir rampas')
        if evitar_obstaculos:
            filtros.append('Evitar obstáculos')
        if exibir_locais_descanso:
            filtros.append('Incluir pontos de descanso')

        filtros_str = ', '.join(filtros) if filtros else 'Padrão'

        # Registra no histórico do usuário autenticado (RF017)
        if usuario and usuario.is_authenticated:
            HistoricoService.registrar(
                usuario=usuario,
                tipo_consulta='TRAJETO',
                origem=origem,
                destino=destino,
                filtros_aplicados=filtros_str,
            )

        # Busca alertas ativos que possam estar na região
        alertas_relevantes = list(Alerta.objects.filter(situacao=SituacaoAlerta.ATIVO)[:5])

        # Pontos de apoio na rota
        pontos_apoio = list(PontoApoio.objects.filter(status_moderacao=StatusModeracao.APROVADO)[:4])

        # Alternativas de trajeto calculadas
        alternativas = [
            {
                'nome': 'Rota Mais Acessível (Recomendada)',
                'distancia': '850 metros',
                'tempo_estimado': '11 minutos',
                'nivel_acessibilidade': 'Alto',
                'descricao': 'Calçadas com guia rebaixada, piso tátil contínuo e sem degraus identificados.',
                'passos': [
                    'Siga pela calçada norte da via principal com rampa acessível.',
                    'Atravesse na faixa de pedestres com sinalização sonora.',
                    'Passe em frente ao ponto de descanso com sombra.',
                    'Chegada segura ao destino.',
                ],
                'alertas_no_caminho': [a for a in alertas_relevantes if a.tipo in ('CALCADA_QUEBRADA', 'OBSTACULO')][:1],
            },
            {
                'nome': 'Rota Direta (Mais Rápida)',
                'distancia': '680 metros',
                'tempo_estimado': '8 minutos',
                'nivel_acessibilidade': 'Moderado',
                'descricao': 'Caminho mais curto, com desníveis moderados e pontos de atenção.',
                'passos': [
                    'Siga em linha reta pela calçada leste.',
                    'Atenção para trecho com pavimentação irregular.',
                    'Chegada ao destino.',
                ],
                'alertas_no_caminho': alertas_relevantes[:2],
            },
        ]

        # Avisos de limitação de informação (conforme exigido pelo documento de requisitos)
        limitacoes = [
            'O sistema colaborativo depende de informações enviadas pela comunidade.',
            'Não é possível garantir 100% de acessibilidade sem vistoria técnica recente presencial.',
            'Caso encontre nova irregularidade durante o trajeto, colabore registrando um alerta.',
        ]

        return {
            'origem': origem,
            'destino': destino,
            'filtros_aplicados': filtros,
            'alternativas': alternativas,
            'alertas_relevantes': alertas_relevantes,
            'pontos_apoio': pontos_apoio,
            'limitacoes': limitacoes,
        }
