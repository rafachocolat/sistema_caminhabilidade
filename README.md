# Sistema de Caminhabilidade 🚶‍♂️♿

Plataforma colaborativa e acessível desenvolvida para auxiliar pedestres e pessoas com mobilidade reduzida a consultar condições de calçadas, planejar rotas a pé com filtros de acessibilidade, localizar pontos de apoio urbano e compartilhar localização com grupos de confiança.

Desenvolvido para a **Avaliação Integrada de Programação Orientada a Objetos (POO)**.

---

## 🛠️ Tecnologias Utilizadas

* **Linguagem:** Python 3.12 (Orientação a Objetos)
* **Framework:** Django 6.1 (Arquitetura MVT + Camada de Serviços)
* **Persistência / Banco de Dados:** PostgreSQL (via `psycopg 3` e Django ORM) + Suporte a SQLite para testes
* **Frontend:** HTML5, CSS3 responsivo (Design System com paleta `#0D4739`), Leaflet JS (OpenStreetMap)
* **Interface de Gerenciamento:** DBeaver e Django Admin

---

## 📌 Funcionalidades Implementadas (Mínimo de 7 exigidas)

O sistema possui **mais de 7 funcionalidades completas com fluxo de ponta a ponta, regras de negócio e persistência**:

1. **Cadastro de Usuários com Perfil de Acessibilidade:** Registro com tipo de deficiência motora e necessidades específicas (evitar degraus, precisar de rampas, locais de descanso).
2. **Autenticação e Controle de Sessão:** Login seguro por e-mail, encerramento de sessão via POST e proteção de rotas privadas.
3. **Registro de Alertas e Irregularidades Urbanas:** Cadastro de buracos, calçadas danificadas e falta de rampas com coordenadas geográficas e fotos.
4. **Validação Colaborativa de Alertas:** Confirmação coletiva da persistência ou resolução de um alerta com atualização automática após limiar de confirmações.
5. **Denúncia e Moderação de Alertas:** Denúncia com protocolo único para alertas incorretos ou duplicados.
6. **Mapeamento e Exibição de Pontos de Apoio:** Cadastro e consulta de bancos, sombra, água potável e banheiros públicos.
7. **Consulta e Filtro de Trajetos Acessíveis:** Cálculo e identificação de alertas no percurso conforme restrições de mobilidade.
8. **Grupos de Confiança:** Criação de redes de apoio privadas com código único e compartilhamento voluntário de localização.
9. **Histórico de Consultas:** Armazenamento e limpeza de consultas frequentes pelo usuário.

---

## 🧬 Pilares de Programação Orientada a Objetos (60% da Avaliação)

Consulte o documento detalhado em [`docs/poo.md`](docs/poo.md) demonstrando:
* **Abstração:** Modelagem das entidades urbanas (`Usuario`, `Alerta`, `PontoApoio`, `GrupoConfianca`) e isolamento da lógica em classes de serviço (`services/`).
* **Encapsulamento:** Camada de serviço contendo as regras de negócio, métodos controlados de mutação e exceções de domínio personalizadas.
* **Herança:** Extensão de `AbstractUser`, `django.views.View` (Class-Based Views) e `forms.ModelForm`.
* **Polimorfismo:** Sobrescrita de métodos `get()`, `post()`, `clean()` e `__str__()` nas views, formulários e modelos.

---

## 🗄️ Banco de Dados

* O script SQL DDL com a estrutura das tabelas está disponível em: [`schema_banco.sql`](schema_banco.sql).
* Instruções detalhadas de conexão com o PostgreSQL e DBeaver: [`docs/adr/0004-postgresql-e-dbeaver.md`](docs/adr/0004-postgresql-e-dbeaver.md).

---

## 🚀 Como Executar o Projeto

1. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure o arquivo `.env`:**
   Copie `.env.example` para `.env` ou configure as credenciais do seu PostgreSQL:
   ```ini
   DB_ENGINE=postgresql
   POSTGRES_DB=caminhabilidade
   POSTGRES_USER=postgres
   POSTGRES_PASSWORD=sua_senha
   POSTGRES_HOST=localhost
   POSTGRES_PORT=5432
   ```

3. **Aplique as Migrações:**
   ```bash
   python manage.py migrate
   ```

4. **Popule com dados iniciais de teste:**
   ```bash
   python manage.py popular_dados
   ```
   *Cria o usuário `rafael@exemplo.com` (senha: `admin12345`), 3 alertas urbanos, pontos de apoio e grupos.*

5. **Inicie o Servidor:**
   ```bash
   python manage.py runserver
   ```
   Acesse no navegador: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

6. **Rodar os Testes Automatizados:**
   ```bash
   python manage.py test
   ```

---

## 📚 Documentação do Projeto

* 📋 **PRD (Documento de Requisitos do Produto):** [`docs/prd/0001-sistema-de-caminhabilidade.md`](docs/prd/0001-sistema-de-caminhabilidade.md)
* 📐 **Arquitetura do Sistema:** [`docs/arquitetura.md`](docs/arquitetura.md)
* 📜 **Especificações Técnicas (Specs):** Diretório [`docs/specs/`](docs/specs/) (Specs 0001 a 0006)
* 🏛️ **Decisões de Arquitetura (ADRs):** Diretório [`docs/adr/`](docs/adr/)
* 🧩 **Skills Utilizadas:** Diretório [`.agents/skills/`](.agents/skills/)
