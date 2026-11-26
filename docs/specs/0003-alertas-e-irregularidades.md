# Spec 0003: Alertas e Irregularidades

- **Status:** Implementado
- **Requisitos:** RF006, RF007, RF008, RF015, RF016, RF018 do [PRD 0001](../prd/0001-sistema-de-caminhabilidade.md)
- **Depende de:** [Spec 0001](0001-fundacao.md), [Spec 0002](0002-autenticacao-e-perfil.md)

## Modelos

### `Alerta` (`alertas`)

| Campo | Tipo | Regras |
|-------|------|--------|
| `autor` | ForeignKey(Usuario) | SET_NULL, null=True (LGPD) |
| `tipo` | CharField(30) | choices: buraco, calcada_quebrada, sem_rampa, degrau, outro |
| `descricao` | TextField | obrigatório |
| `endereco` | CharField(200) | obrigatório |
| `latitude` | DecimalField(9,6) | obrigatório |
| `longitude` | DecimalField(9,6) | obrigatório |
| `foto` | ImageField | opcional, upload para `alertas/fotos/` |
| `situacao` | CharField(20) | choices: ativo, em_analise, corrigido; default ativo |
| `criado_em` | DateTimeField | auto_now_add |
| `atualizado_em` | DateTimeField | auto_now |

### `ConfirmacaoAlerta` (`alertas`)

| Campo | Tipo | Regras |
|-------|------|--------|
| `alerta` | ForeignKey(Alerta) | CASCADE |
| `usuario` | ForeignKey(Usuario) | CASCADE |
| `tipo` | CharField(20) | choices: continua, corrigido |
| `confirmado_em` | DateTimeField | auto_now_add |

- Constraint: um usuário confirma cada alerta no máximo uma vez

### `DenunciaAlerta` (`alertas`)

| Campo | Tipo | Regras |
|-------|------|--------|
| `alerta` | ForeignKey(Alerta) | CASCADE |
| `autor` | ForeignKey(Usuario) | SET_NULL, null=True |
| `motivo` | CharField(50) | choices: falso, duplicado, outro |
| `descricao` | TextField | opcional |
| `protocolo` | CharField(20) | único, gerado automaticamente |
| `criado_em` | DateTimeField | auto_now_add |

### `AuditoriaAlerta` (`alertas`)

| Campo | Tipo | Regras |
|-------|------|--------|
| `alerta` | ForeignKey(Alerta) | CASCADE |
| `usuario` | ForeignKey(Usuario) | SET_NULL, null=True |
| `acao` | CharField(50) | ex: criado, editado, removido, situacao_alterada |
| `detalhe` | TextField | opcional |
| `realizado_em` | DateTimeField | auto_now_add |

## Services

### `AlertaService`

| Método | Regra |
|--------|-------|
| `listar(filtros)` | Filtra por tipo, situação e idade; retorna queryset público |
| `obter(alerta_id)` | Lança `AlertaNaoEncontrado` se inexistente |
| `criar(usuario, dados)` | Cria alerta + registra auditoria `criado` |
| `editar(usuario, alerta_id, dados)` | Verifica autoria ou staff; registra auditoria `editado`; lança `SemPermissao` |
| `solicitar_remocao(usuario, alerta_id, motivo)` | Autor ou admin; muda situação para `em_analise`; registra auditoria `remocao_solicitada` |

### `ConfirmacaoService`

| Método | Regra |
|--------|-------|
| `confirmar(usuario, alerta_id, tipo)` | Lança `LimiteConfirmacaoAtingido` se usuário já confirmou; cria `ConfirmacaoAlerta`; se ≥5 confirmações `corrigido` → atualiza situação do alerta |

### `DenunciaService`

| Método | Regra |
|--------|-------|
| `denunciar(usuario, alerta_id, dados)` | Gera protocolo único; cria `DenunciaAlerta`; retorna protocolo |

## Rotas (`app_name = "alertas"`)

| Rota | Nome | View | Métodos | Acesso |
|------|------|------|---------|--------|
| `/alertas/` | `lista` | `AlertaListView` | GET | Público |
| `/alertas/novo/` | `criar` | `AlertaCreateView` | GET, POST | Autenticado |
| `/alertas/<pk>/` | `detalhe` | `AlertaDetailView` | GET | Público |
| `/alertas/<pk>/editar/` | `editar` | `AlertaUpdateView` | GET, POST | Autor ou Admin |
| `/alertas/<pk>/remover/` | `remover` | `AlertaRemoverView` | GET, POST | Autor ou Admin |
| `/alertas/<pk>/confirmar/` | `confirmar` | `ConfirmarAlertaView` | GET, POST | Autenticado |
| `/alertas/<pk>/denunciar/` | `denunciar` | `DenunciarAlertaView` | GET, POST | Autenticado |

## Comportamento

### Listagem (RF007)
- Filtros via GET: `tipo`, `situacao`, `dias` (idade em dias)
- Visitantes podem listar e ver detalhes
- Autor do alerta oculto no detalhe público (LGPD / RF015)

### Cadastro de irregularidade (RF006)
- Coordenadas obrigatórias (latitude + longitude)
- Foto opcional; upload validado (tipo MIME, tamanho máximo 5 MB)
- Auditoria registrada na criação

### Confirmação colaborativa (RF008)
- Usuário autenticado confirma `continua` ou `corrigido`
- Limite: uma confirmação por usuário por alerta (`LimiteConfirmacaoAtingido`)
- ≥5 confirmações do tipo `corrigido` → situação do alerta muda para `corrigido` automaticamente

### Edição/remoção (RF016)
- Apenas autor ou staff pode editar
- Remoção registrada em auditoria com motivo

### Denúncia (RF018)
- Gera protocolo único retornado ao usuário
- Encaminhada para moderação (painel admin)

## Admin

- `Alerta`: list_display com tipo, situação, endereço, criado_em; filtros por situação e tipo
- `DenunciaAlerta`: list_display com protocolo, motivo, criado_em
- `AuditoriaAlerta`: somente leitura

## Testes

- [x] Criação de alerta por usuário autenticado
- [x] Listagem pública de alertas
- [x] Detalhe oculta autor (LGPD)
- [x] Confirmação registra e atualiza situação com ≥5 confirmações corrigidas
- [x] Segunda confirmação do mesmo usuário lança `LimiteConfirmacaoAtingido`
- [x] Denúncia gera protocolo único
- [x] Edição bloqueada para usuário sem permissão
