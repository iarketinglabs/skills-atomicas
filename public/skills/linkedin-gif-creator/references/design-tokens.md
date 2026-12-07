# Tokens de design

A skill separa **estrutura** (`assets/templates/base.css`, igual para todas as marcas) de **identidade** (tokens do tema e da marca). Assim a mesma skill serve a qualquer empresa: troque o tema ou os tokens, sem mexer no código.

## 1. Tokens

Cada tema define sete cores e duas fontes. O roteiro pode sobrescrever qualquer uma.

| Token | Papel | Usado em |
|---|---|---|
| `bg` | fundo do canvas | fundo de toda a peça |
| `surface` | fundo de cards e colunas | itens, colunas de comparação |
| `ink` | texto principal | títulos, rótulos |
| `muted` | texto secundário | subtítulo, texto de apoio, nota |
| `accent` | cor de destaque | badges, número de destaque, CTA, coluna recomendada |
| `accent_ink` | texto sobre o acento | número do badge, texto do CTA |
| `line` | borda de cards | contornos |

Fontes: `fonts.title` e `fonts.body` (strings CSS, ex.: `Inter, Segoe UI, Arial, sans-serif`). `weight_title` define o peso do título (800 ou 900).

Sobrescrita no roteiro:

```json
"brand": {
  "theme": "ink",
  "tokens": {"accent": "#F59E0B", "accent_ink": "#111111"},
  "fonts": {"title": "Montserrat, Arial, sans-serif"},
  "handle": "@minhaempresa"
}
```

## 2. Temas prontos

Seis temas neutros, todos validados no contraste mínimo. São pontos de partida, não identidades.

| Tema | Fundo | Tom | Acento | Quando usar |
|---|---|---|---|---|
| `ink` | azul-marinho escuro | claro | ciano | dados, processos, tecnologia |
| `paper` | creme | grafite | terracota | tom editorial e acolhedor |
| `signal` | branco | azul-noite | azul | neutro, lê bem em qualquer feed |
| `editorial` | preto suave | areia | laranja-vermelho | manchetes e opinião |
| `contrast` | preto puro | branco | amarelo | máximo contraste para leitura pequena |
| `mono` | cinza muito claro | preto | preto (acento sóbrio) | minimalista |

## 3. Como derivar a identidade de uma marca

Se o usuário tem manual de marca, extraia:

1. **Fundo**: a cor de fundo mais usada nas peças da marca.
2. **Texto**: a cor de texto principal. Se só existe em preto e branco, use `ink` = preto ou branco conforme o fundo.
3. **Acento**: uma cor da marca que tenha contraste com o fundo ≥ 3:1 e um texto sobre ela ≥ 4,5:1 (`accent_ink`).
4. **Fonte**: a família da marca, **se estiver instalada** no ambiente de render. Se não estiver, o navegador usa a próxima da lista. Inclua sempre um fallback.

Se a cor de marca não passa no contraste, **não force**. Escolha uma variação mais escura ou mais clara da mesma família e diga isso ao usuário.

Se não há marca definida, use um tema pronto e avise que é neutro. Não invente cores de marca.

## 4. Regras de cor

- No máximo quatro cores visíveis numa cena: fundo, texto, muted e acento. Surface e line são tons de apoio.
- Cor sozinha não carrega categoria: acrescente rótulo ou ícone.
- Sem gradiente, sem textura de ruído, sem sombra difusa. Eles pesam o GIF (cores demais por quadro) e pioram a leitura em tela pequena.
- Fundo escuro com texto claro é o padrão mais seguro para legibilidade em celular. Fundo claro também funciona; o que importa é o contraste.

## 5. Consistência em série

Posts de uma mesma série (ex.: uma sequência de 5 GIFs) devem:

- usar o mesmo tema e os mesmos tokens;
- manter a mesma posição do rodapé (handle e CTA);
- manter a mesma estrutura de capa (kicker, título, subtítulo);
- variar só o conteúdo e o papel.

Essa repetição ajuda o leitor a reconhecer a série. Não sacrifique contraste ou hierarquia para manter uma assinatura visual.

## 6. Onde alterar cada coisa

- Cores e fontes da peça: `brand` no roteiro.
- Tamanhos de texto: `meta.type_scale` no roteiro (respeitando os mínimos de `composition-and-legibility.md`).
- Estrutura visual (espaçamentos, bordas, raio): `assets/templates/base.css`. Mudança nele vale para todas as peças. Teste com `selftest.py` depois.
- Novo tema: crie `assets/themes/<nome>.json` com os sete tokens e as fontes. O lint valida o contraste.
