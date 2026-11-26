from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from contas.exceptions import CredenciaisInvalidas, EmailJaCadastrado, SenhaNaoConfere
from contas.models import LocalReferencia, PerfilAcessibilidade, TipoLocal
from contas.services.usuario_service import UsuarioService
from contas.services.perfil_service import PerfilService
from contas.services.local_referencia_service import LocalReferenciaService
from contas.services.historico_service import HistoricoService

Usuario = get_user_model()


class ContasServiceTest(TestCase):
    def test_cadastro_usuario_sucesso(self):
        """RF001: Visitante cria conta com dados válidos e perfil de acessibilidade é gerado."""
        user = UsuarioService.criar_usuario(
            nome_completo='Rafael Teste',
            email='rafael@teste.com',
            senha='senhaSegura123',
            confirmar_senha='senhaSegura123',
            deficiencia_fisica='cadeira_rodas',
            evitar_degraus=True,
            precisar_rampas=True,
            encontrar_locais_descanso=True,
        )
        self.assertIsNotNone(user.pk)
        self.assertEqual(user.email, 'rafael@teste.com')
        self.assertTrue(user.check_password('senhaSegura123'))

        perfil = PerfilAcessibilidade.objects.get(usuario=user)
        self.assertTrue(perfil.evitar_degraus)
        self.assertTrue(perfil.precisar_rampas)
        self.assertTrue(perfil.encontrar_locais_descanso)

    def test_cadastro_email_duplicado(self):
        """RF001: Impede cadastrar e-mail duplicado."""
        UsuarioService.criar_usuario(
            nome_completo='User 1',
            email='duplicado@teste.com',
            senha='senhaSegura123',
            confirmar_senha='senhaSegura123',
        )
        with self.assertRaises(EmailJaCadastrado):
            UsuarioService.criar_usuario(
                nome_completo='User 2',
                email='duplicado@teste.com',
                senha='senhaSegura123',
                confirmar_senha='senhaSegura123',
            )

    def test_cadastro_senha_divergente(self):
        """RF001: Impede cadastro com senha divergente."""
        with self.assertRaises(SenhaNaoConfere):
            UsuarioService.criar_usuario(
                nome_completo='User Divergente',
                email='divergente@teste.com',
                senha='senhaSegura123',
                confirmar_senha='outraSenha456',
            )

    def test_autenticacao_login_e_logout(self):
        """RF002: Autenticação com credenciais corretas e bloqueio com incorretas."""
        UsuarioService.criar_usuario(
            nome_completo='Auth User',
            email='auth@teste.com',
            senha='senhaSegura123',
            confirmar_senha='senhaSegura123',
        )
        user = UsuarioService.autenticar_usuario('auth@teste.com', 'senhaSegura123')
        self.assertEqual(user.email, 'auth@teste.com')

        with self.assertRaises(CredenciaisInvalidas):
            UsuarioService.autenticar_usuario('auth@teste.com', 'senhaErrada')

    def test_locais_referencia_e_anti_idor(self):
        """RF012 / RS003: Salva local de referência e bloqueia exclusão por outro usuário."""
        u1 = UsuarioService.criar_usuario('User 1', 'u1@teste.com', 'senha12345', 'senha12345')
        u2 = UsuarioService.criar_usuario('User 2', 'u2@teste.com', 'senha12345', 'senha12345')

        local = LocalReferenciaService.criar(
            usuario=u1,
            nome='Casa',
            endereco='Rua A, 100',
            latitude=-9.6658,
            longitude=-35.7350,
            tipo_local=TipoLocal.CASA,
        )
        self.assertEqual(LocalReferenciaService.listar_por_usuario(u1).count(), 1)
        self.assertEqual(LocalReferenciaService.listar_por_usuario(u2).count(), 0)

        # u2 não pode excluir o local de u1
        from contas.exceptions import PermissaoNegadaLocal
        with self.assertRaises(PermissaoNegadaLocal):
            LocalReferenciaService.excluir(usuario=u2, local_id=local.id)


class ContasViewTest(TestCase):
    def test_view_cadastro_get_e_post(self):
        res = self.client.get(reverse('contas:cadastro'))
        self.assertEqual(res.status_code, 200)

        post_data = {
            'nome_completo': 'Visitante Web',
            'email': 'visitante@web.com',
            'senha': 'senhaValida123',
            'confirmar_senha': 'senhaValida123',
            'deficiencia_fisica': 'nao_informar',
        }
        res_post = self.client.post(reverse('contas:cadastro'), post_data)
        self.assertEqual(res_post.status_code, 302)
        self.assertTrue(Usuario.objects.filter(email='visitante@web.com').exists())

    def test_view_login_e_logout(self):
        UsuarioService.criar_usuario('Login Web', 'login@web.com', 'senhaValida123', 'senhaValida123')

        res = self.client.post(reverse('contas:entrar'), {
            'email': 'login@web.com',
            'senha': 'senhaValida123',
        })
        self.assertEqual(res.status_code, 302)

        # Logout via POST (RS002)
        res_logout = self.client.post(reverse('contas:sair'))
        self.assertEqual(res_logout.status_code, 302)
