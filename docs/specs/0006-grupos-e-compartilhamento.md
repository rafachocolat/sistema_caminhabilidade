# Spec 0006: Grupos de Confiança e Compartilhamento de Localização

- **Status:** Implementado
- **Requisitos:** RF010, RF011, RF013 do [PRD 0001](../prd/0001-sistema-de-caminhabilidade.md)
- **Depende de:** [Spec 0001](0001-fundacao.md), [Spec 0002](0002-autenticacao-e-perfil.md)

## Modelos

### `GrupoConfianca` (`grupos`)

| Campo | Tipo | Regras |
|-------|------|--------|
| `nome` | CharField(100) | obrigatório |
| `criador` | ForeignKey(Usuario) | SET_NULL, null=True |
| `codigo_acesso` | CharField(20) | único, gerado automaticamente (8 chars hex maiúsculo) |
| `criado_em` | DateTimeField | auto_now_add |

### `MembroGrupo` (`grupos`)

| Campo | Tipo | Regras |
|-------|------|--------|
| `grupo` | ForeignKey(GrupoConfianca) | CASCADE |
| `usuario` | ForeignKey(Usuario) | CASCADE |
| `papel` | CharField(20) | choices: admin, membro; default membro |
| `entrou_em` | DateTimeField | auto_now_add |

- Constraint unique_together: (`grupo`, `usuario`)

### `CompartilhamentoLocalizacao` (`grupos`)

| Campo | Tipo | Regras |
|-------|------|--------|
| `membro` | OneToOneField(MembroGrupo) | CASCADE |
| `ativo` | BooleanField | default False — consentimento explícito (RS) |
| `latitude_atual` | DecimalField(9,6) | nullable |
| `longitude_atual` | DecimalField(9,6) | nullable |
| `atualizado_em` | DateTimeField | auto_now |

### `NotificacaoChegadaSaida` (`grupos`)

| Campo | Tipo | Regras |
|-------|------|--------|
| `grupo` | ForeignKey(GrupoConfianca) | CASCADE |
| `usuario_origem` | ForeignKey(Usuario) | SET_NULL, null=True |
| `local_referencia` | ForeignKey(LocalReferencia) | SET_NULL, null=True |
| `tipo` | CharField(10) | choices: chegada, saida |
| `disparado_em` | DateTimeField | auto_now_add |

## Services

### `GrupoService`

| Método | Regra |
|--------|-------|
| `listar(usuario)` | Retorna grupos onde o usuário é membro |
| `criar(usuario, dados)` | Cria grupo + adiciona criador como `admin`; gera `codigo_acesso` único |
| `obter(usuario, grupo_id)` | Anti-IDOR: lança `SemPermissao` se usuário não for membro |
| `convidar(admin_usuario, grupo_id, email)` | Verifica papel admin; adiciona membro pelo e-mail; lança `UsuarioNaoEncontrado` ou `JaMembro` |
| `entrar_por_codigo(usuario, codigo)` | Busca grupo pelo código; lança `CodigoInvalido` se não existir; adiciona como `membro` |

### `LocalizacaoService`

| Método | Regra |
|--------|-------|
| `atualizar_consentimento(usuario, grupo_id, ativo)` | Liga/desliga compartilhamento; consentimento explícito obrigatório (RF011) |
| `atualizar_posicao(usuario, grupo_id, lat, lon)` | Só atualiza se `ativo=True`; registra posição |

### `NotificacaoService`

| Método | Regra |
|--------|-------|
| `disparar(usuario, grupo_id, local_id, tipo)` | Verifica que usuário é membro do grupo; cria `NotificacaoChegadaSaida`; notifica outros membros (RF013) |

## Rotas (`app_name = "grupos"`)

| Rota | Nome | View | Métodos | Acesso |
|------|------|------|---------|--------|
| `/grupos/` | `lista` | `GrupoListView` | GET | Autenticado |
| `/grupos/novo/` | `criar` | `GrupoCreateView` | GET, POST | Autenticado |
| `/grupos/<pk>/` | `detalhe` | `GrupoDetailView` | GET | Membro |
| `/grupos/<pk>/convidar/` | `convidar` | `GrupoConvidarView` | GET, POST | Admin do grupo |
| `/grupos/entrar/` | `entrar_codigo` | `GrupoEntrarCodigoView` | GET, POST | Autenticado |
| `/grupos/<pk>/localizacao/` | `localizacao` | `CompartilhamentoUpdateView` | GET, POST | Membro |
| `/grupos/<pk>/notificar/` | `notificar` | `DispararNotificacaoView` | GET, POST | Membro |

## Comportamento

### Criação de grupo (RF010)
1. GET: exibe `GrupoForm` com campo nome
2. POST: `GrupoService.criar()` → gera código único → criador adicionado como admin → redireciona para detalhe do grupo
3. Código exibido no detalhe para compartilhar com outros

### Convite e entrada (RF010)
- **Por e-mail:** admin do grupo informa e-mail; `GrupoService.convidar()` adiciona usuário existente
- **Por código:** usuário informa código; `GrupoService.entrar_por_codigo()` busca e adiciona

### Compartilhamento de localização (RF011)
- Desligado por padrão (`ativo=False`) — consentimento explícito
- Usuário ativa/desativa a qualquer momento via `CompartilhamentoUpdateView`
- Posição visível apenas para membros do mesmo grupo

### Notificações de chegada/saída (RF013)
- Usuário seleciona local de referência e tipo (chegada/saída)
- `NotificacaoService.disparar()` cria registro e notifica membros do grupo
- Notificação atual via listagem no detalhe do grupo (push em tempo real fora do escopo desta versão)

## Admin

- `GrupoConfianca`: list_display com nome, codigo_acesso, criador, criado_em
- `MembroGrupo`: list_display com grupo, usuario, papel
- `CompartilhamentoLocalizacao`: list_display com membro, ativo, atualizado_em

## Testes

- [x] Criação de grupo adiciona criador como admin com código gerado
- [x] Entrada por código válido adiciona membro
- [x] Código inválido lança `CodigoInvalido`
- [x] Anti-IDOR: acesso ao detalhe bloqueado para não-membro
- [x] Compartilhamento de localização desligado por padrão
- [x] Disparo de notificação registra chegada/saída
