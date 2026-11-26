from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from contas.models import LocalReferencia, TipoLocal
from contas.services.usuario_service import UsuarioService
from contas.services.local_referencia_service import LocalReferenciaService
from alertas.models import Alerta, TipoIrregularidade, SituacaoAlerta
from alertas.services.alerta_service import AlertaService
from alertas.services.confirmacao_service import ConfirmacaoService
from pontos_apoio.models import PontoApoio, CategoriaPonto
from pontos_apoio.services.ponto_apoio_service import PontoApoioService
from grupos.services.grupo_service import GrupoService
from grupos.services.localizacao_service import LocalizacaoService
from grupos.models.compartilhamento import EstadoCompartilhamento

Usuario = get_user_model()


class Command(BaseCommand):
    help = 'Popula o banco com os dados iniciais do protótipo Figma (RF001 a RF018)'

    def handle(self, *args, **options):
        self.stdout.write('Populando dados iniciais...')

        # 1. Usuário principal Rafael (administrador e usuário do protótipo)
        user, criado = Usuario.objects.get_or_create(
            email='rafael@exemplo.com',
            defaults={
                'username': 'rafael',
                'nome_completo': 'Rafael',
                'deficiencia_fisica': 'nao_informar',
                'is_staff': True,
                'is_superuser': True,
            }
        )
        if criado:
            user.set_password('admin12345')
            user.save()
            self.stdout.write(self.style.SUCCESS('Usuário rafael@exemplo.com criado com senha admin12345'))

        # Usuário colaborador
        colaborador, _ = Usuario.objects.get_or_create(
            email='maria@exemplo.com',
            defaults={
                'username': 'maria',
                'nome_completo': 'Maria Silva',
                'deficiencia_fisica': 'baixa_mobilidade',
            }
        )
        if _:
            colaborador.set_password('senha12345')
            colaborador.save()

        # 2. Alertas exatamente como no Figma (Imagem 4)
        if not Alerta.objects.filter(endereco_referencia__icontains='Acácias').exists():
            alerta1 = AlertaService.criar(
                autor=user,
                tipo=TipoIrregularidade.CALCADA_QUEBRADA,
                endereco_referencia='Rua das Acácias · a 180 m',
                latitude=-9.666000,
                longitude=-35.736500,
                descricao='Calçada em manutenção com desvio acessível sinalizado temporariamente.',
            )
            self.stdout.write(f'Alerta criado: {alerta1}')

        if not Alerta.objects.filter(endereco_referencia__icontains='Av. Central').exists():
            alerta2 = AlertaService.criar(
                autor=colaborador,
                tipo=TipoIrregularidade.AUSENCIA_RAMPA,
                endereco_referencia='Av. Central · a 320 m',
                latitude=-9.664200,
                longitude=-35.732500,
                descricao='Rampa de acesso livre com guia rebaixada e piso tátil regular.',
            )
            # Confirmação recente
            ConfirmacaoService.confirmar(
                alerta_id=alerta2.id,
                usuario=user,
                situacao_informada='CORRIGIDO',
                comentario='Verificado presencialmente há 20 minutos, obra entregue e calçada desobstruída.',
            )
            self.stdout.write(f'Alerta criado: {alerta2}')

        if not Alerta.objects.filter(endereco_referencia__icontains='Flores').exists():
            alerta3 = AlertaService.criar(
                autor=user,
                tipo=TipoIrregularidade.BURACO,
                endereco_referencia='Travessa das Flores, próximo à padaria',
                latitude=-9.665400,
                longitude=-35.734500,
                descricao='Buraco na calçada dificultando passagem de cadeira de rodas e carrinhos de bebê.',
            )
            self.stdout.write(f'Alerta criado: {alerta3}')

        # 3. Pontos de Apoio (RF009)
        if not PontoApoio.objects.filter(nome__icontains='Praça das Flores').exists():
            PontoApoioService.criar(
                autor=user,
                categoria=CategoriaPonto.BANCO,
                nome='Praça das Flores',
                endereco_referencia='Praça das Flores, Centro',
                latitude=-9.666800,
                longitude=-35.738000,
                descricao='Bancos com encosto confortável, ampla área sombreada por árvores e piso plano.',
            )

        if not PontoApoio.objects.filter(categoria=CategoriaPonto.PONTO_ABRIGO).exists():
            PontoApoioService.criar(
                autor=user,
                categoria=CategoriaPonto.PONTO_ABRIGO,
                nome='Ponto de Ônibus Acessível Central',
                endereco_referencia='Av. Central, altura 200',
                latitude=-9.665000,
                longitude=-35.735500,
                descricao='Ponto de transporte coberto com assento prioritário e rampa de embarque.',
            )

        if not PontoApoio.objects.filter(categoria=CategoriaPonto.BEBEDOURO).exists():
            PontoApoioService.criar(
                autor=user,
                categoria=CategoriaPonto.BEBEDOURO,
                nome='Bebedouro Público Adaptado',
                endereco_referencia='Largo do Teatro Municipal',
                latitude=-9.663500,
                longitude=-35.731000,
                descricao='Bebedouro em dupla altura (acessível para cadeirantes e pessoas de baixa estatura).',
            )

        # 4. Locais de Referência do Rafael (RF012)
        if not LocalReferencia.objects.filter(usuario=user).exists():
            LocalReferenciaService.criar(
                usuario=user,
                nome='Minha Casa',
                endereco='Rua das Acácias, 150',
                latitude=-9.666500,
                longitude=-35.737000,
                tipo_local=TipoLocal.CASA,
            )
            LocalReferenciaService.criar(
                usuario=user,
                nome='Trabalho / Escritório',
                endereco='Av. Central, 800',
                latitude=-9.663000,
                longitude=-35.730500,
                tipo_local=TipoLocal.TRABALHO,
            )

        # 5. Grupo de Confiança (RF010 / RF011)
        if not user.grupos_criados.exists():
            grupo = GrupoService.criar_grupo(
                criador=user,
                nome='Família & Cuidadores',
                descricao='Acompanhamento voluntário e seguro das caminhadas do dia a dia.',
            )
            GrupoService.convidar_por_email(grupo.id, user, 'maria@exemplo.com')
            LocalizacaoService.atualizar_compartilhamento(
                usuario=user,
                grupo_id=grupo.id,
                estado=EstadoCompartilhamento.ATIVO,
                latitude=-9.666000,
                longitude=-35.736500,
            )
            self.stdout.write(f'Grupo criado: {grupo.nome} (Código: {grupo.codigo_acesso})')

        self.stdout.write(self.style.SUCCESS('Dados populados com sucesso!'))
