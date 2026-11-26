# Estado atual

Atualizado em: 2026-11-19

## Em andamento

Nenhum.

## Próximos passos

1. O usuário pode conectar seu banco local PostgreSQL configurando as variáveis no `.env` e visualizando tabelas no DBeaver.
2. Executar `python manage.py runserver` e acessar `http://127.0.0.1:8000/`.

## Resolvido

- [x] Fundação do projeto Django configurada com MVT + Services conforme a especificação arquitetural de labiv20262.
- [x] Implementação de RF001 (Cadastro de usuário com perfil de acessibilidade) e RF002 (Login/Logout seguro).
- [x] Implementação de RF003 (Perfil de acessibilidade), RF012 (Locais de referência) e RF017 (Histórico de consultas).
- [x] Implementação de RF006, RF007, RF008, RF015, RF016 e RF018 (Alertas de irregularidades, visualização, confirmações colaborativas, edição, remoção e denúncias).
- [x] Implementação de RF009 (Pontos de apoio: bancos, sombra, bebedouros, banheiros).
- [x] Implementação de RF004, RF005 e RF014 (Visualização do mapa Leaflet, cálculo de trajetos com filtros de acessibilidade e fallback offline).
- [x] Implementação de RF010, RF011 e RF013 (Grupos de confiança, compartilhamento de localização com consentimento e notificações de chegada/saída).
- [x] Design visual 100% fiel ao protótipo do Figma (cores verde floresta `#0D4739`, cards arredondados `24px`, badges de status, inputs com ícones, layout responsivo para smartphones e desktops).
- [x] Configuração e driver para conexão com PostgreSQL (`psycopg 3`) e DBeaver, com fallback de desenvolvimento.
- [x] Suíte com 19 testes automatizados passando com 100% de sucesso, incluindo teste de arquitetura.
