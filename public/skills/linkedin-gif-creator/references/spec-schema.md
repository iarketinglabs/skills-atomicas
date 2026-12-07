# Esquema do roteiro (JSON)

O roteiro é um arquivo JSON que descreve a peça inteira. `scripts/lint_spec.py` valida; `scripts/render_gif.py` renderiza. Campos desconhecidos e chaves que começam com `_` são ignorados (use `_note` para anotações).

## 1. Estrutura geral

```json
{
  "meta": { ... },
  "brand": { ... },
  "cta": { ... },
  "loop": { ... },
  "scenes": [ ... ]
}
```

## 2. `meta`

| Campo | Tipo | Padrão | Regra |
|---|---|---|---|
| `role` | texto | `framework` | `framework`, `lista`, `demo` ou `declaracao` |
| `size` | `[largura, altura]` | `[1080, 1350]` | `[1080, 1350]` (4:5) ou `[1080, 1080]` (1:1) |
| `frame_ms` | número | `100` | entre 20 e 200 |
| `hold_ms` | número | `1400` | espera padrão de cada cena |
| `lang` | texto | `pt-BR` | idioma do documento |
| `reference` | booleano | `false` | marca a peça como referência para salvar; não altera limites de itens |
| `type_scale` | objeto | ver abaixo | tamanhos em px; respeita os mínimos |

`type_scale` aceita as chaves `cover` (124), `title` (96), `statement` (88), `subtitle` (46), `item` (48), `text` (38), `note` (30), `stat` (240). Mínimos: `title`, `cover`, `statement` 56; `subtitle`, `item`, `text`, `stat` 36; `note` 30.

## 3. `brand`

| Campo | Tipo | Regra |
|---|---|---|
| `theme` | texto | um de `ink`, `paper`, `signal`, `editorial`, `contrast`, `mono` (padrão `ink`) |
| `tokens` | objeto | sobrescreve `bg`, `surface`, `ink`, `muted`, `accent`, `accent_ink`, `line` (hex) |
| `fonts` | objeto | `title` e `body`, strings CSS de família |
| `handle` | texto | assinatura no rodapé, ex.: `@minhaempresa` |

Os tokens sobrescritos são validados pelo lint. Se o contraste cair abaixo do mínimo, o render não roda.

## 4. `cta`

Obrigatório. Use `kind: "none"` quando não houver pedido.

| Campo | Tipo | Regra |
|---|---|---|
| `kind` | texto | `keyword`, `follow`, `save`, `link` ou `none` |
| `keyword` | texto | obrigatório em `keyword`; 2 a 14 letras, sem espaço |
| `label` | texto | rótulo próprio do rodapé; até 6 palavras |

Rótulo padrão por tipo: `keyword` → "Comente PALAVRA"; `follow` → "Siga {handle}" ou "Siga para mais"; `save` → "Salve este post"; `link` → "Veja o link na legenda".

## 5. `loop`

| Campo | Tipo | Padrão | Regra |
|---|---|---|---|
| `end_hold_ms` | número | `2500` | espera do último quadro; mínimo 2500 |

## 6. `scenes`

Lista de 1 a 12 cenas. Cada cena tem `type`. Campos comuns opcionais: `kicker` (texto pequeno acima do título), `title`, `subtitle`, `hold_ms` (espera desta cena).

### `cover`
- `title` (obrigatório). `subtitle`, `kicker`, `hold_ms`.
- Sem revelação. Estática pelo tempo de `hold_ms`.

### `steps`
- `title` (obrigatório). `items` (obrigatório): de 2 a 4 com `columns` 1 (padrão), ou de 2 a 6 com `columns: 2`. Mais que isso: divida em duas cenas.
- Cada item: `label` (obrigatório), `text` (opcional).
- `columns` (1 ou 2, padrão 1): uma coluna vertical ou grade de duas colunas.
- `focus` (booleano, padrão `true`)
- `step_ms` (número): intervalo entre etapas. Padrão 700 com `focus`, 450 sem.

### `cards`
- `title` (obrigatório). `items` (obrigatório): até 6 em 2 colunas (padrão), até 3 em 1 coluna.
- Cada item: `label` (obrigatório), `text` (opcional), `icon` (opcional, nome de `assets/icons` sem `.svg`).
- `columns` (1 ou 2). Padrão: 2.

### `compare`
- `left` e `right` (obrigatórios): cada um com `label` (obrigatório) e `items` (lista de textos, até 6 recomendado).
- `title` opcional, mas recomendado.
- A coluna `right` recebe o acento.

### `stat`
- `value` (obrigatório): o número ou a expressão curta, ex.: `10 min`.
- `label` (obrigatório): o que o número mede.
- `note` (opcional): fonte ou marcação de dado fictício.

### `statement`
- `text` (obrigatório): a frase inteira.
- `note` (opcional).

### `image`
- `src` (obrigatório): caminho relativo ao arquivo do roteiro (ex.: `diagram.svg`). O arquivo precisa existir.
- `alt` (opcional): texto alternativo da imagem.
- `caption` (opcional): legenda curta abaixo da imagem.
- `title` (opcional).

## 7. Tempos de revelação (referência)

Em milissegundos, a partir do início da cena: primeiro elemento animado em 350; etapas em 700 (com `focus`) ou 450; segunda coluna de comparação 350 depois da primeira; rótulo de `stat` 450 depois do número; fade de 220. A duração da cena é o instante final da animação mais `hold_ms`. A última cena usa no mínimo `loop.end_hold_ms`.

## 8. Exemplo mínimo

```json
{
  "meta": {"role": "framework", "size": [1080, 1350]},
  "brand": {"theme": "signal", "handle": "@exemplo.perfil"},
  "cta": {"kind": "keyword", "keyword": "ROTEIRO"},
  "scenes": [
    {"type": "cover", "kicker": "Processo", "title": "Como revisar uma proposta em 4 etapas", "hold_ms": 1800},
    {"type": "steps", "title": "4 etapas para revisar uma proposta", "items": [
      {"label": "Defina o objetivo", "text": "O que o cliente precisa decidir?"},
      {"label": "Confira premissas"},
      {"label": "Teste o risco"},
      {"label": "Feche a versão"}
    ]}
  ]
}
```

Exemplos completos e sintéticos estão em `assets/examples/`. Fixtures com defeitos conhecidos estão em `evals/fixtures/`.
