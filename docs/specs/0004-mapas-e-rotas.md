# Spec 0004: Mapas e Consulta de Rotas

- **Status:** Implementado
- **Requisitos:** RF004, RF005, RF014 do [PRD 0001](../prd/0001-sistema-de-caminhabilidade.md)
- **Depende de:** [Spec 0001](0001-fundacao.md), [Spec 0002](0002-autenticacao-e-perfil.md), [Spec 0003](0003-alertas-e-irregularidades.md)

## Modelos

O app `mapas` não possui modelos próprios. Consome dados de `alertas.Alerta`, `pontos_apoio.PontoApoio` e `contas.HistoricoConsulta`.

## Services

### `MapaService`

| Método | Regra |
|--------|-------|
| `obter_marcadores()` | Retorna alertas ativos e pontos de apoio aprovados como lista de dicts serializáveis |
| `obter_marcadores_proximos(lat, lon, raio_km)` | Filtra marcadores dentro do raio informado (cálculo via distância euclidiana simples) |

### `RotaService`

| Método | Regra |
|--------|-------|
| `calcular(origem, destino, perfil)` | Retorna dicionário com `origem`, `destino`, `alertas_no_caminho` (lista), `limitacoes` (lista de strings), `distancia_estimada_km` |
| `_alertas_no_caminho(origem, destino)` | Retorna alertas ativos cujas coordenadas estejam próximas à linha reta origem→destino |

Nota: o cálculo de rota desta versão é uma aproximação baseada em texto e linha reta. Integração com API de roteamento real está fora do escopo desta versão.

## Rotas (`app_name = "mapas"`)

| Rota | Nome | View | Métodos | Acesso |
|------|------|------|---------|--------|
| `/mapas/` | `mapa` | `MapaView` | GET | Público |
| `/mapas/trajeto/` | `trajeto` | `TrajetoView` | GET, POST | Público |
| `/mapas/api/marcadores/` | `api_marcadores` | `MapaMarcadoresApiView` | GET | Público |

## Comportamento

### Mapa geral (RF004)
1. GET `/mapas/`: renderiza `mapa_geral.html` com saudação ao usuário autenticado (ou "Visitante")
2. Template carrega Leaflet via CDN; `mapa.js` faz GET em `/mapas/api/marcadores/` e plota marcadores
3. Fallback: se Leaflet não carregar ou API falhar, exibe mensagem "Mapa indisponível no momento"
4. Exibe alertas de acessibilidade próximos abaixo do mapa (seção "Perto de você")

### Consulta de trajeto (RF005, RF014)
1. GET `/mapas/trajeto/`: exibe `ConsultaTrajetoForm` com campos origem, destino
2. POST: `RotaService.calcular()` com perfil do usuário autenticado (preferências de acessibilidade) ou perfil vazio para visitante
3. Resultado: lista de alertas no caminho + limitações conhecidas + distância estimada
4. Se usuário autenticado: `HistoricoService.registrar()` salva a consulta (RF017)
5. Redireciona para página de resultado com contexto da rota

### API de marcadores (RF004)
- GET `/mapas/api/marcadores/`: retorna JSON com lista de marcadores
- Cada marcador: `{ tipo, lat, lon, titulo, descricao }`
- Consumido pelo `mapa.js` via `fetch()`

## Testes

- [x] Mapa renderiza sem erro para visitante e autenticado
- [x] API de marcadores retorna JSON válido
- [x] Consulta de trajeto com origem e destino retorna alertas no caminho
- [x] Consulta de trajeto por usuário autenticado registra no histórico
- [x] Filtros de acessibilidade do perfil são aplicados na consulta
