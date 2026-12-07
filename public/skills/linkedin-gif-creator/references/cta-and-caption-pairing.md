# CTA e par GIF + legenda

O GIF e a legenda são um par: o GIF mostra e resume; a legenda explica, dá contexto e pede a ação. Um CTA claro e igual nos dois lugares converte melhor do que dois pedidos diferentes.

## 1. Tipos de CTA (`cta.kind`)

| Tipo | Como aparece no rodapé | Quando usar | Ex. de legenda |
|---|---|---|---|
| `keyword` | "Comente PALAVRA" | Entregar um material, modelo ou guia a quem comentar | "Comente ROTEIRO e eu envio o modelo." |
| `follow` | "Siga @perfil" ou "Siga para mais" | Série recorrente com continuidade | "Siga para a próxima etapa." |
| `save` | "Salve este post" | Peça de referência | "Salve para consultar quando precisar." |
| `link` | "Veja o link na legenda" | Oferta ou recurso com URL | "O link está no primeiro comentário." |
| `none` | sem barra de CTA | Peça de opinião ou humor sem pedido | — |

Regras:

- **Um CTA por GIF.** Dois pedidos (comentar e seguir) dispersam. Escolha o principal.
- **Um verbo, um destino.** "Comente" pede comentário; não peça também "salve" no mesmo rodapé.
- **O mesmo pedido na legenda.** Se o GIF diz "Comente ROTEIRO", a legenda usa a mesma palavra-chave e o mesmo verbo. Divergência entre CTA do GIF e da legenda foi uma falha citada nas peças analisadas.
- **Palavra-chave**: 2 a 14 letras, sem espaço, em caixa alta no rodapé. Use uma palavra que o leitor entende sem explicação.

## 2. Divisão de trabalho entre GIF e legenda

| O GIF faz | A legenda faz |
|---|---|
| Mostra a estrutura, o processo ou o número | Explica o porquê e dá contexto |
| Resume a promessa em 2 a 10 palavras | Desenvolve a promessa com exemplo e prova |
| Ilustra a sequência | Descreve o que o leitor vai fazer com ela |
| Carrega o CTA visual | Repete o CTA em palavras e explica o que acontece depois |

- Não repita a legenda inteira dentro do GIF. Se o detalhe está nas duas, uma delas é redundante e o leitor sai da peça mais cansado.
- Se a legenda cita uma quantidade (ex.: "7 passos"), o GIF precisa ter a mesma quantidade. O lint confere título e itens do GIF, mas não lê a legenda inteira: revise isso na mão.

## 3. Como escrever a legenda com o lint

1. Escreva o texto da legenda em `legenda.txt`.
2. Rode: `python scripts/lint_spec.py roteiro.json --caption legenda.txt`.
3. O lint bloqueia se:
   - a palavra-chave do GIF não aparece na legenda;
   - a legenda passa de 3.000 caracteres (limite de referência de posts).
4. Revise na mão:
   - o verbo do CTA está na legenda (comente, salve, siga, veja);
   - o link, se houver, está na legenda ou no primeiro comentário, conforme o CTA;
   - a legenda não promete o que o GIF não mostra (ver `content-and-didactics.md`).

## 4. Texto alternativo (alt text)

O render gera `alt-text.txt` a partir dos títulos e rótulos do roteiro. Revise antes de publicar:

- descreva o que a imagem mostra e a ideia principal, em 1 a 3 frases;
- não repita "GIF" nem "animação" como conteúdo;
- se o GIF tem número, inclua o número;
- o alt text é para leitores de tela; não coloque CTA nele.

## 5. Quando não há CTA

Peça de humor, frase de efeito ou opinião pode ficar sem CTA (`kind: none`). Ainda assim, a legenda deve ter uma pergunta ou um convite leve, se o objetivo for conversa. A ausência de CTA é uma escolha, não um esquecimento.
