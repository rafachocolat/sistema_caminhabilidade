# PRD 0001: Sistema de Caminhabilidade

- **Status:** Aceito
- **Data:** 2026-11-19
- **Especificações:** [fundação](../specs/0001-fundacao.md), [autenticação e perfil](../specs/0002-autenticacao-e-perfil.md), [alertas e irregularidades](../specs/0003-alertas-e-irregularidades.md), [mapas e rotas](../specs/0004-mapas-e-rotas.md), [pontos de apoio](../specs/0005-pontos-de-apoio.md), [grupos e compartilhamento](../specs/0006-grupos-e-compartilhamento.md)

## Objetivo

Fornecer uma plataforma colaborativa para auxiliar pedestres e pessoas com necessidades especiais de mobilidade a consultar e registrar condições de calçadas, planejar rotas a pé com filtros de acessibilidade, localizar pontos de apoio (bancos, sombra, água, banheiros) e compartilhar localização com grupos de confiança.

## Perfis de Uso

| Perfil | Quem é | O que precisa fazer |
|---|---|---|
| Visitante | Qualquer pessoa sem login | Visualizar mapa, consultar rotas com alertas e criar uma conta |
| Usuário Autenticado | Pedestre ou pessoa com deficiência com conta | Cadastrar alertas de calçadas, confirmar problemas colaborativamente, manter perfil de acessibilidade, salvar locais e criar grupos |
| Administrador | Usuário de gestão / moderação | Moderar denúncias, aprovar pontos de apoio e gerenciar auditorias no painel administrativo |

## Requisitos Funcionais

- **RF001 – Cadastro de usuário:** Visitante cria conta com Nome, E-mail único, Senha com confirmação, Deficiência física opcional e preferências de mobilidade.
- **RF002 – Login e logout:** Autenticação por e-mail e senha com respostas neutras e encerramento de sessão via POST.
- **RF003 – Perfil de acessibilidade:** Configuração de filtros pessoais (evitar degraus, precisar de rampas, pontos de descanso, deficiência informada).
- **RF004 – Visualização do mapa:** Mapa interativo (Leaflet) exibindo marcadores de irregularidades e pontos de apoio com fallback para falha de conexão.
- **RF005 – Consulta de trajetos a pé:** Cálculo de alternativas de rotas acessíveis identificando alertas no caminho e destacando limitações conhecidas.
- **RF006 – Cadastro de irregularidades:** Registro de buracos, calçadas quebradas, degraus e ausência de rampas com coordenadas, endereço e foto opcional.
- **RF007 – Exibição de alertas:** Listagem e mapa com filtros por tipo, situação (ativo, em análise, corrigido) e idade do alerta.
- **RF008 – Confirmação de alertas:** Usuários informam se problema continua ou foi corrigido, atualizando colaborativamente o estado do alerta.
- **RF009 – Cadastro de pontos de apoio:** Registro de bancos de descanso, sombra, água potável e banheiros públicos.
- **RF010 – Criação de grupos de confiança:** Criação de grupos privados com convites por e-mail e código único de acesso.
- **RF011 – Compartilhamento de localização:** Compartilhamento voluntário e em tempo real com integrantes autorizados do grupo com consentimento explícito.
- **RF012 – Cadastro de locais de referência:** Salvar locais do dia a dia (Casa, Trabalho, Ponto de ônibus) com coordenadas e tipo.
- **RF013 – Notificações de chegada e saída:** Notificar membros autorizados do grupo quando o usuário chegar ou sair de um local salvo.
- **RF014 – Filtros de acessibilidade:** Filtragem combinável de trajetos conforme necessidades de mobilidade.
- **RF015 – Consulta detalhada de alerta:** Exibição de histórico e detalhes de irregularidades com ocultação de dados pessoais do autor (LGPD).
- **RF016 – Edição ou remoção solicitada:** Autor ou admin edita ou solicita remoção com motivo registrado em auditoria.
- **RF017 – Histórico de consultas:** Histórico de trajetos pesquisados com opção de repetição ou limpeza pelo usuário.
- **RF018 – Denúncia de alerta incorreto:** Denúncias contra alertas falsos ou duplicados com protocolo único e envio para moderação.

## Requisitos Não Funcionais e Segurança

- **RNF001 a RNF012:** Interface responsiva móvel/desktop, WCAG 2.2 AA, mensagens de erro claras, integridade atômica em transações, fallback de mapas e logs estruturados sem dados sensíveis.
- **RS001 a RS014 (OWASP Top 10):** Hash de senhas adaptativo, cookies de sessão seguros, proteção anti-IDOR nos services, proteção CSRF, sanitização e validação de uploads de imagem, trilha de auditoria e conformidade com a LGPD.
