# Demonstração dos Pilares de Programação Orientada a Objetos (POO)

Este documento demonstra como os **4 Pilares da POO** foram fundamentados e implementados na arquitetura do **Sistema de Caminhabilidade**, atendendo a 60% do critério de avaliação da disciplina.

---

## 1. Abstração

A abstração consiste em modelar entidades do mundo real em classes, isolando comportamentos e regras de negócio essenciais e ocultando detalhes irrelevantes.

* **Modelos de Domínio (`models/`):**
  * `Usuario` (`contas/models/usuario.py`): Abstrai o conceito de pedestre/usuário com atributos de acessibilidade (`deficiencia_fisica`, `descricao_necessidade`).
  * `Alerta` (`alertas/models/alerta.py`): Abstrai uma irregularidade urbana (calçada danificada, falta de rampa, buracos), contendo localização geográfica, foto e estado de validação coletiva (`ativo`, `em_analise`, `corrigido`).
  * `PontoApoio` (`pontos_apoio/models/ponto_apoio.py`): Abstrai locais de apoio urbano (bancos, sombra, água potável, banheiros).
  * `GrupoConfianca` (`grupos/models/grupo.py`): Abstrai redes de apoio mútuo com geração de códigos criptográficos de acesso.

* **Camada de Serviços (`services/`):**
  * Cada regra de negócio é abstraída em classes de serviço estáticas/especializadas (`UsuarioService`, `AlertaService`, `ConfirmacaoService`, `RotaService`, `GrupoService`). As views desconhecem detalhes de persistência e transações atômicas, consumindo apenas contratos de alto nível.

---

## 2. Encapsulamento

O encapsulamento protege o estado interno dos objetos, restringindo o acesso direto a atributos e garantindo que validações e mutações ocorram exclusivamente por métodos controlados.

* **Camada de Serviço como Barreira de Encapsulamento:**
  * O acesso e a mutação de dados não são expostos diretamente aos templates ou views. Por exemplo, a mudança de situação de um alerta para `corrigido` em `ConfirmacaoService` só acontece quando a regra de 5 confirmações é atingida.
* **Exceções de Domínio Personalizadas (`exceptions.py`):**
  * Encapsulam regras violadas em tipos explícitos: `EmailJaCadastrado`, `LimiteConfirmacaoAtingido`, `SemPermissao`, `CodigoInvalido`.
* **Proteção de Dados Sensíveis e Anti-IDOR:**
  * O método `LocalReferenciaService.listar(usuario)` e `GrupoService.obter(usuario, grupo_id)` encapsulam a regra de integridade de que nenhum usuário pode acessar dados de terceiros sem permissão.

---

## 3. Herança

A herança permite reutilizar e estender comportamentos a partir de classes base bem consolidadas.

* **Herança de Modelos:**
  * `Usuario` estende `django.contrib.auth.models.AbstractUser`, reaproveitando toda a gestão segura de hash de senhas, sessões e permissões, e adicionando campos de mobilidade e acessibilidade.
  * Todas as entidades de persistência herdam de `django.db.models.Model`.
* **Herança de Views (MVT - Class-Based Views):**
  * Todas as views do sistema herdam diretamente de `django.views.View` (`CadastroView`, `EntrarView`, `AlertaListView`, `AlertaCreateView`, etc.), sobrescrevendo os métodos `get()` e `post()`.
* **Herança de Formulários:**
  * Classes herdam de `django.forms.Form` e `django.forms.ModelForm`, herdando rotinas de higienização de inputs (`clean_*`) e validação automática contra CSRF e XSS.

---

## 4. Polimorfismo

O polimorfismo permite que diferentes classes respondam a uma mesma interface ou método de formas específicas.

* **Tratamento de Requisições HTTP nas Views:**
  * As diferentes classes de visualização implementam a assinatura padrão `dispatch`, `get(request, *args, **kwargs)` e `post(request, *args, **kwargs)`, comportando-se conforme o contexto daquela tela (renderização de HTML, API JSON de marcadores, ou redirecionamento pós-mutação).
* **Representação Textual de Objetos (`__str__`):**
  * Cada modelo polimorficamente sobrescreve o método `__str__()` para retornar identificações legíveis específicas em logs, painel admin e auditorias:
    * `Alerta.__str__()`: `"Calçada irregular - Rua das Acácias"`
    * `PontoApoio.__str__()`: `"Banco de descanso - Praça Central"`
* **Polimorfismo nos Formulários e Validadores:**
  * Diferentes formulários sobrescrevem o método `clean()` e `save()` para aplicar validações específicas de cada tipo de dado.
