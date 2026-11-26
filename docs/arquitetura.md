# Arquitetura do Sistema de Caminhabilidade

O projeto segue rigorosamente o padrão MVT com as regras de negócio concentradas na camada de Service, conforme definido nas diretrizes de engenharia de software da disciplina (Lab IV / labiv20262) e na [ADR 0001](adr/0001-mvt-com-camada-de-service.md).

## Fluxo de uma requisição

```mermaid
flowchart LR
    Requisicao([Requisição HTTP]) --> URL
    URL --> View
    View -->|valida entrada| Form
    View -->|chama| Service
    Service --> Model[Model / ORM PostgreSQL]
    View -->|renderiza| Template[Template HTML5 + CSS3]
    View -->|redireciona| Redirect[Redirect HTTP]
    Template --> Resposta([Resposta])
    Redirect --> Resposta
```

## Regras das Camadas

### Views (`<app>/views/`)
- Toda view é uma classe que herda diretamente de `django.views.View` (ou de `LoginRequiredMixin, View`).
- Implementam apenas os métodos HTTP necessários (`get`, `post`).
- Não utilizam generic views (`ListView`, `CreateView`, `LoginView` etc.) nem views baseadas em função.
- Não contêm lógica de negócio nem acessam o ORM diretamente.
- Convertem exceções de domínio vindas dos services em respostas HTTP (`Http404`, mensagens de erro ou formulários).
- `login()` e `logout()` são chamados nas views, pois dependem da sessão e do objeto `request`.

### Services (`<app>/services/`)
- Concentram 100% da lógica de negócio e consultas ao ORM.
- Não recebem o objeto `request` e não retornam `HttpResponse`.
- Protegem transações com `transaction.atomic()` em operações interdependentes.
- Comunicam falhas através de exceções de domínio em `<app>/exceptions.py`.
- Aplicam controles de acesso no nível de objeto (anti-IDOR).

### Forms (`<app>/forms/`)
- Validam o formato dos dados de entrada do usuário e renderizam os campos na interface.
- A persistência no banco é realizada exclusivamente pelo Service.

### Models (`<app>/models/`)
- Definem os esquemas relacionais de tabelas, campos, chaves estrangeiras, constraints e metadados.

### Banco de Dados (PostgreSQL + DBeaver)
- O banco de dados relacional principal é o **PostgreSQL** com o driver `psycopg` (versão 3).
- Compatível e homologado com o **DBeaver** para inspeção e modelagem gráfica.
- Suporta fallback transparente para SQLite para testes automatizados locais.

### Design e Acessibilidade (WCAG 2.2 AA)
- Interface responsiva com base no protótipo Figma (paleta de cores verde floresta `#0D4739`, cartões arredondados, contrastes adequados, foco acessível e etiquetas semânticas).
