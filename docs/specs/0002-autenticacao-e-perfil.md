# Spec 0002: Autenticação e Perfil de Acessibilidade

- **Status:** Implementado
- **Requisitos:** RF001, RF002, RF003, RF012, RF017 do [PRD 0001](../prd/0001-sistema-de-caminhabilidade.md)
- **Depende de:** [Spec 0001](0001-fundacao.md)

## Modelos

### `PerfilAcessibilidade` (`contas`)

| Campo | Tipo | Regras |
|-------|------|--------|
| `usuario` | OneToOneField(Usuario) | CASCADE |
| `evitar_degraus` | BooleanField | default False |
| `precisar_rampas` | BooleanField | default False |
| `encontrar_descanso` | BooleanField | default False |

### `LocalReferencia` (`contas`)

| Campo | Tipo | Regras |
|-------|------|--------|
| `usuario` | ForeignKey(Usuario) | CASCADE |
| `nome` | CharField(100) | obrigatório |
| `tipo` | CharField(20) | choices: casa, trabalho, ponto_onibus, outro |
| `latitude` | DecimalField(9,6) | obrigatório |
| `longitude` | DecimalField(9,6) | obrigatório |
| `criado_em` | DateTimeField | auto_now_add |

### `HistoricoConsulta` (`contas`)

| Campo | Tipo | Regras |
|-------|------|--------|
| `usuario` | ForeignKey(Usuario) | CASCADE |
| `origem` | CharField(200) | obrigatório |
| `destino` | CharField(200) | obrigatório |
| `consultado_em` | DateTimeField | auto_now_add |

## Services

### `UsuarioService`

| Método | Regra |
|--------|-------|
| `cadastrar(dados)` | Valida unicidade de e-mail; cria `Usuario` + `PerfilAcessibilidade`; lança `EmailJaCadastrado` se duplicado |
| `autenticar(email, senha)` | Retorna usuário ou `None` (mensagem neutra — RS005) |

### `PerfilService`

| Método | Regra |
|--------|-------|
| `atualizar(usuario, dados)` | Atualiza `PerfilAcessibilidade`; cria se não existir (get_or_create) |

### `LocalReferenciaService`

| Método | Regra |
|--------|-------|
| `listar(usuario)` | Retorna apenas locais do próprio usuário (anti-IDOR) |
| `criar(usuario, dados)` | Cria local vinculado ao usuário autenticado |
| `remover(usuario, local_id)` | Verifica propriedade antes de deletar; lança `LocalNaoEncontrado` se não for do usuário |

### `HistoricoService`

| Método | Regra |
|--------|-------|
| `registrar(usuario, origem, destino)` | Cria entrada; limita a 50 registros por usuário (remove os mais antigos) |
| `listar(usuario)` | Retorna histórico do próprio usuário, ordenado por `consultado_em` desc |
| `limpar(usuario)` | Apaga todo o histórico do usuário |

## Rotas (`app_name = "contas"`)

| Rota | Nome | View | Métodos | Acesso |
|------|------|------|---------|--------|
| `/contas/cadastro/` | `cadastro` | `CadastroView` | GET, POST | Visitante |
| `/contas/entrar/` | `entrar` | `EntrarView` | GET, POST | Visitante |
| `/contas/sair/` | `sair` | `SairView` | POST | Autenticado |
| `/contas/perfil/` | `perfil` | `PerfilView` | GET, POST | Autenticado |
| `/contas/locais/` | `locais_referencia` | `LocalReferenciaListView` | GET | Autenticado |
| `/contas/locais/novo/` | `local_criar` | `LocalReferenciaCreateView` | GET, POST | Autenticado |
| `/contas/locais/<pk>/remover/` | `local_remover` | `LocalReferenciaDeleteView` | POST | Autenticado (dono) |
| `/contas/historico/` | `historico` | `HistoricoConsultaListView` | GET | Autenticado |
| `/contas/historico/limpar/` | `historico_limpar` | `HistoricoLimparView` | POST | Autenticado |

## Comportamento

### Cadastro (RF001)
1. GET: exibe `CadastroForm` com campos nome, e-mail, senha, confirmar senha, deficiência (radio), descrição (opcional), preferências de acessibilidade (checkboxes)
2. POST válido: `UsuarioService.cadastrar()` → faz login automático → redireciona para `/mapas/`
3. POST inválido ou `EmailJaCadastrado`: reexibe formulário com erros

### Login (RF002)
1. GET: exibe `LoginForm`
2. POST válido: `UsuarioService.autenticar()` → `login()` → redireciona para `next` ou `/mapas/`
3. Credenciais inválidas: mensagem neutra "E-mail ou senha incorretos" (RS005)
4. Logout: apenas POST, encerra sessão e redireciona para `/contas/entrar/`

### Perfil (RF003)
1. GET: exibe preferências atuais preenchidas
2. POST: `PerfilService.atualizar()` → mensagem de sucesso → redireciona para `/contas/perfil/`

### Locais de referência (RF012)
- Anti-IDOR: `LocalReferenciaService` filtra sempre por `usuario=request.user`
- Remoção apenas via POST com verificação de propriedade

### Histórico (RF017)
- Limpeza apenas via POST
- Limite de 50 entradas por usuário; excedentes mais antigos são removidos automaticamente

## Testes

- [x] Cadastro com e-mail novo cria usuário e perfil
- [x] Cadastro com e-mail duplicado exibe erro
- [x] Login com credenciais corretas autentica e redireciona
- [x] Login com credenciais erradas retorna mensagem neutra
- [x] Logout via POST encerra sessão
- [x] Perfil só acessível para autenticados
- [x] Local de referência: criação, listagem e remoção apenas pelo dono
- [x] Histórico: registro, listagem e limpeza
