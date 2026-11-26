# ADR 0004: PostgreSQL como banco de dados e integração com DBeaver

- **Status:** Aceito
- **Data:** 2026-11-19

## Contexto

O Sistema de Caminhabilidade manipula dados colaborativos com relacionamentos entre usuários, perfis de acessibilidade, alertas georreferenciados, pontos de apoio, confirmações da comunidade e grupos de confiança. Para persistência robusta, integridade referencial, consultas espaciais e concorrência em produção, foi definido o uso do **PostgreSQL** com ferramenta de inspeção gráfica **DBeaver**.

## Decisão

1. Adotar o **PostgreSQL** como o banco de dados relacional oficial do projeto.
2. Utilizar o driver oficial moderno **`psycopg` (versão 3)**, que possui suporte nativo no Django 5 e 6 e alto desempenho assíncrono e binário.
3. Parametrizar a conexão através de variáveis de ambiente no arquivo `.env`:
   - `POSTGRES_DB`: Nome do banco (padrão: `caminhabilidade_db`)
   - `POSTGRES_USER`: Usuário do banco (padrão: `postgres`)
   - `POSTGRES_PASSWORD`: Senha de acesso
   - `POSTGRES_HOST`: Servidor (padrão: `localhost`)
   - `POSTGRES_PORT`: Porta (padrão: `5432`)
4. Prover chave `DB_ENGINE=sqlite` opcional para permitir execução de testes unitários isolados em ambientes de integração contínua (CI/sandbox) sem dependência de serviço externo em execução.
5. Garantir que todas as tabelas e relacionamentos criados pelas migrações do Django possam ser inspecionados, consultados e diagramados graficamente no **DBeaver**.

## Como conectar via DBeaver

1. No DBeaver, clique em **Nova Conexão** -> **PostgreSQL**.
2. Preencha os campos com as configurações do seu `.env`:
   - **Host:** `localhost`
   - **Port:** `5432`
   - **Database:** `caminhabilidade_db`
   - **Username:** `postgres`
   - **Password:** `<sua_senha>`
3. Clique em **Testar Conexão** e em seguida em **Concluir**.
4. Expanda `Databases` -> `caminhabilidade_db` -> `Schemas` -> `public` -> `Tables`. Todas as tabelas do sistema (`contas_usuario`, `alertas_alerta`, `pontos_apoio_pontoapoio`, `grupos_grupoconfianca`, etc.) estarão disponíveis para consulta SQL e visualização de dados.
