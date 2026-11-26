# Spec 0005: Pontos de Apoio

- **Status:** Implementado
- **Requisitos:** RF009 do [PRD 0001](../prd/0001-sistema-de-caminhabilidade.md)
- **Depende de:** [Spec 0001](0001-fundacao.md), [Spec 0002](0002-autenticacao-e-perfil.md)

## Modelo `PontoApoio` (`pontos_apoio`)

| Campo | Tipo | Regras |
|-------|------|--------|
| `cadastrado_por` | ForeignKey(Usuario) | SET_NULL, null=True |
| `tipo` | CharField(30) | choices: banco_descanso, sombra, agua_potavel, banheiro_publico, outro |
| `nome` | CharField(150) | obrigatório |
| `descricao` | TextField | opcional |
| `endereco` | CharField(200) | obrigatório |
| `latitude` | DecimalField(9,6) | obrigatório |
| `longitude` | DecimalField(9,6) | obrigatório |
| `aprovado` | BooleanField | default False; aprovado por admin |
| `criado_em` | DateTimeField | auto_now_add |

## Services

### `PontoApoioService`

| Método | Regra |
|--------|-------|
| `listar(apenas_aprovados)` | Se `apenas_aprovados=True`, filtra `aprovado=True`; padrão True para visitantes |
| `obter(ponto_id)` | Lança `PontoNaoEncontrado` se inexistente |
| `criar(usuario, dados)` | Cria ponto com `aprovado=False`; aguarda moderação do admin |
| `aprovar(admin, ponto_id)` | Verifica `is_staff`; seta `aprovado=True`; lança `SemPermissao` se não for staff |

## Rotas (`app_name = "pontos_apoio"`)

| Rota | Nome | View | Métodos | Acesso |
|------|------|------|---------|--------|
| `/pontos-apoio/` | `lista` | `PontoApoioListView` | GET | Público |
| `/pontos-apoio/novo/` | `criar` | `PontoApoioCreateView` | GET, POST | Autenticado |
| `/pontos-apoio/<pk>/` | `detalhe` | `PontoApoioDetailView` | GET | Público |

## Comportamento

### Listagem (RF009)
- Visitantes veem apenas pontos `aprovado=True`
- Usuários autenticados veem também os seus próprios não aprovados (pendentes)
- Filtro por tipo via GET `?tipo=banco_descanso`

### Cadastro (RF009)
1. GET: exibe `PontoApoioForm`
2. POST válido: `PontoApoioService.criar()` → ponto criado com `aprovado=False` → mensagem "Ponto enviado para aprovação" → redireciona para `/pontos-apoio/`
3. POST inválido: reexibe formulário com erros

### Aprovação
- Realizada exclusivamente pelo painel Django admin
- Apenas usuários `is_staff=True` podem aprovar

### Mapa
- Pontos aprovados são incluídos nos marcadores da API `/mapas/api/marcadores/` como tipo `ponto_apoio`

## Admin

- `PontoApoio`: list_display com nome, tipo, aprovado, criado_em; ação de aprovar em massa; filtro por aprovado e tipo

## Testes

- [x] Criação de ponto por usuário autenticado (aprovado=False)
- [x] Listagem pública retorna apenas aprovados
- [x] Detalhe de ponto inexistente retorna 404
- [x] Visitante não acessa formulário de criação (redireciona para login)
