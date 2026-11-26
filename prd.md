# PRD: Sistema de Caminhabilidade

O documento completo de requisitos de produto encontra-se em:
👉 **[docs/prd/0001-sistema-de-caminhabilidade.md](docs/prd/0001-sistema-de-caminhabilidade.md)**

---

## Resumo dos Requisitos Funcionais

* **RF001 – Cadastro de usuário:** Visitante cria conta com Nome, E-mail único, Senha com confirmação, Deficiência física opcional e preferências de mobilidade.
* **RF002 – Login e logout:** Autenticação por e-mail e senha com respostas neutras e encerramento de sessão via POST.
* **RF003 – Perfil de acessibilidade:** Configuração de filtros pessoais (evitar degraus, precisar de rampas, pontos de descanso, deficiência informada).
* **RF004 – Visualização do mapa:** Mapa interativo (Leaflet) exibindo marcadores de irregularidades e pontos de apoio com fallback para falha de conexão.
* **RF005 – Consulta de trajetos a pé:** Cálculo de alternativas de rotas acessíveis identificando alertas no caminho e destacando limitações conhecidas.
* **RF006 – Cadastro de irregularidades:** Registro de buracos, calçadas quebradas, degraus e ausência de rampas com coordenadas, endereço e foto opcional.
* **RF007 – Exibição de alertas:** Listagem e mapa com filtros por tipo, situação (ativo, em análise, corrigido) e idade do alerta.
* **RF008 – Confirmação de alertas:** Usuários informam se problema continua ou foi corrigido, atualizando colaborativamente o estado do alerta.
* **RF009 – Cadastro de pontos de apoio:** Registro de bancos de descanso, sombra, água potável e banheiros públicos.
* **RF010 – Criação de grupos de confiança:** Criação de grupos privados com convites por e-mail e código único de acesso.
* **RF011 – Compartilhamento de localização:** Compartilhamento voluntário e em tempo real com integrantes autorizados do grupo com consentimento explícito.
* **RF012 – Cadastro de locais de referência:** Salvar locais do dia a dia (Casa, Trabalho, Ponto de ônibus) com coordenadas e tipo.
* **RF013 – Notificações de chegada e saída:** Notificar membros autorizados do grupo quando o usuário chegar ou sair de um local salvo.
* **RF014 – Filtros de acessibilidade:** Filtragem combinável de trajetos conforme necessidades de mobilidade.
* **RF015 – Consulta detalhada de alerta:** Exibição de histórico e detalhes de irregularidades com ocultação de dados pessoais do autor (LGPD).
* **RF016 – Edição ou remoção solicitada:** Autor ou admin edita ou solicita remoção com motivo registrado em auditoria.
* **RF017 – Histórico de consultas:** Histórico de trajetos pesquisados com opção de repetição ou limpeza pelo usuário.
* **RF018 – Denúncia de alerta incorreto:** Denúncias contra alertas falsos ou duplicados com protocolo único e envio para moderação.
