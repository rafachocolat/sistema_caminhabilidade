# Spec 0001: Fundação — Modelos Base e Configuração

- **Status:** Implementado
- **Decisões:** [ADR 0004 — PostgreSQL e DBeaver](../adr/0004-postgresql-e-dbeaver.md)

## Visão Geral

Estabelece a infraestrutura base do projeto: modelo de usuário customizado, configuração do banco de dados, sistema de templates responsivo, arquivos estáticos e gerenciamento de variáveis de ambiente.

## Modelo `Usuario` (`contas.Usuario`)

| Campo | Tipo | Regras |
|-------|------|--------|
| `email` | EmailField | único, `USERNAME_FIELD` |
| `nome_completo` | CharField(150) | obrigatório |
| `deficiencia_fisica` | CharField(30) | choices, default `nao_informar` |
| `descricao_necessidade` | TextField | opcional |
| `data_cadastro` | DateTimeField | auto, `auto_now_add=True` |

- Herda de `AbstractUser`; `username` mantido mas não usado para login
- `REQUIRED_FIELDS = ['nome_completo']`

## Configuração de Banco de Dados (`core/settings.py`)

- Lê variáveis do arquivo `.env` via parsing manual (sem dependências externas)
- `DB_ENGINE=sqlite` → SQLite (dev/testes); qualquer outro valor → PostgreSQL
- Variáveis PostgreSQL: `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_HOST`, `POSTGRES_PORT`
- `AUTH_USER_MODEL = 'contas.Usuario'`
- Localização: `pt-br` / `America/Maceio`

## Sistema de Templates e Estáticos

- `templates/base.html`: template base com header, bottom nav mobile (Início, Rotas, Alertas, Perfil), bloco de mensagens Django e CDN Leaflet
- `static/css/site.css`: design system com variáveis CSS (`--primary: #0D4739`), cards com `border-radius: 24px`, chips, formulários responsivos
- `static/js/mapa.js`: inicialização do Leaflet, marcadores, geolocalização

## Rotas (`app_name` = cada app)

| Rota raiz | App |
|-----------|-----|
| `/` | redireciona para `/mapas/` |
| `/contas/` | `contas.urls` |
| `/alertas/` | `alertas.urls` |
| `/pontos-apoio/` | `pontos_apoio.urls` |
| `/mapas/` | `mapas.urls` |
| `/grupos/` | `grupos.urls` |
| `/admin/` | Django admin |

## Comando de Seed

`python manage.py popular_dados` — cria usuário de teste, 3 alertas, 1 grupo e locais de referência.

## Testes

- [x] `python manage.py check` retorna 0 issues
- [x] `python manage.py migrate` aplica todas as migrations sem erro
- [x] `python manage.py test` passa todos os testes (19 testes)
- [x] `popular_dados` executa sem erros e cria os dados esperados
