# QA e rubrica

Antes de entregar um GIF, passe por três camadas: checagem automática do roteiro (lint), checagem do arquivo renderizado (QA) e rubrica visual humana ou do agente. Só entregue quando as três passarem.

## 1. Camada 1: lint do roteiro

Comando: `python scripts/lint_spec.py roteiro.json [--caption legenda.txt]`

Bloqueiam (erro):

- título com mais de 10 palavras ou número que não bate com a contagem de itens;
- etapas acima do limite (4 em uma coluna, 6 em duas) ou cards acima do limite (3 em uma coluna, 6 em duas);
- rótulo com mais de 10 palavras;
- orçamento de palavras por cena acima de 1,5x o do papel;
- fonte abaixo do mínimo (ver `composition-and-legibility.md`);
- contraste do tema abaixo do mínimo;
- CTA ausente, tipo inválido ou palavra-chave fora de 2 a 14 letras;
- ícone ou imagem inexistente;
- duração acima de 30 s, quadros acima de 250, quadro final abaixo de 2.500 ms;
- legenda acima de 3.000 caracteres ou palavra-chave do GIF ausente da legenda.

Avisam (não bloqueiam):

- título com menos de 2 palavras;
- rótulo com mais de 6 palavras; texto de apoio com mais de 16 palavras;
- duração fora de 6 a 15 s;
- orçamento acima do papel (mas abaixo de 1,5x);
- tamanho fora de 1080x1350 ou 1080x1080;
- título com mais de 6 palavras em cena com itens (tende a ocupar 3 linhas);
- card com ícone e texto de mais de 8 palavras (tende a estourar a altura);
- emoji no texto;
- falta de assinatura (handle).

Um aviso não é aprovação: leia cada um e decida conscientemente.

O lint verifica correspondências estruturais do roteiro e CTA por palavra-chave, mas não confirma cada afirmação da legenda contra a fonte ou os quadros. Faça a reconciliação editorial abaixo mesmo quando o lint passa.

## 2. Camada 2: render e auditoria de layout

Comando: `python scripts/render_gif.py roteiro.json --out PASTA`

A auditoria do render (no navegador, com o layout real) verifica:

- cada texto marcado com tamanho mínimo tem fonte calculada igual ou acima do mínimo;
- nenhum texto invade a margem segura de 65 px;
- nenhum item, coluna ou corpo transborda a área.

Se houver problema, o render sai com código 4 e o GIF é gerado mesmo assim. **Não entregue um GIF com problema de auditoria.** Corrija o roteiro e renderize de novo.

## 3. Camada 3: QA do arquivo

Comando: `python scripts/qa_gif.py PASTA/nome.gif`

Verifica tamanho, dimensão, quadros, duração, loop, quadro final parado, primeiro e último quadro quase vazios, e gera `preview-360.png` e `contact-sheet.png`.

Avisos graves (código 1): tamanho acima de 5 MB, mais de 250 quadros, primeiro ou último quadro quase vazio.

## 4. Rubrica visual

Abra a prévia de 360 px e a folha de contato. Para cada critério, marque **passa**, **ajustar** ou **falha**.

| # | Critério | Passa quando |
|---|---|---|
| 1 | Título legível a 360 px | Lê-se sem zoom e comunica o tema principal |
| 2 | Promessa clara na capa | Dá para dizer o assunto só olhando o primeiro quadro |
| 3 | Ordem de leitura | O olho segue topo → base sem precisar procurar |
| 4 | Hierarquia | Há um ponto focal por cena |
| 5 | Texto essencial legível | Título, informação necessária para entender a ideia, número e CTA são avaliados separadamente; nenhum detalhe indispensável fica ilegível na prévia |
| 6 | Respiro | Há espaço entre blocos; a cena não parece cheia |
| 7 | Contraste | Texto e acento se distinguem no fundo, inclusive no estado "dim" |
| 8 | Função do movimento | Cada animação revela, destaca, compara, demonstra ou conta |
| 9 | Quadro final | O último quadro é completo e fica parado ≥ 2,5 s |
| 10 | CTA coerente | Há uma ação principal clara; ação, destino e recompensa não se contradizem com a legenda (palavra e verbo coincidem quando o CTA é `keyword`) |
| 11 | Fidelidade entre superfícies | Contagens, números, nomes, ordem, escopo e promessa coincidem entre fonte, legenda, roteiro e quadros |
| 12 | Identidade | Tema e tokens são os da marca (ou neutro, declarado) |
| 13 | Sem invenção | Números e logos têm fonte ou permissão |
| 14 | Acessibilidade | Não há flash rápido; a informação não depende só do movimento |

Critério reprovado em 1, 5, 9, 10 ou 11 bloqueia a entrega. Divergência factual sem fonte que a reconcilie também bloqueia: peça confirmação ou corrija a arte/legenda antes de renderizar. Os demais critérios geram ajuste.

A prévia de 360 px é uma inspeção visual, não um teste com pessoas. Ela não mede atenção, compreensão, retenção ou acessibilidade. Métricas de engajamento por seguidor, como reações divididas pelo tamanho da audiência, não medem atenção.

## 5. Erros frequentes

- Título lindo que só se lê com zoom: encurte e aumente.
- Lista com 9 cards: a grade estoura. Divida em duas peças ou use etapas.
- Texto do rodapé concorrendo com o CTA: rodapé só tem handle e CTA.
- Cena "vazia demais": às vezes falta conteúdo, não falta cor.
- Quadro final que volta a uma tela de título sem o conteúdo: o leitor que pausou perdeu a peça.
- Números, escopo ou promessa divergentes entre legenda e GIF: reconcilie com a fonte antes de entregar.
- Legenda com um pedido diferente do GIF.

## 6. Plano de teste A/B (para medir, não para presumir)

Use quando a meta é descobrir o que funciona para a própria audiência. Mantenha tudo igual, exceto uma variável por vez:

1. **GIF x estático**: mesmo texto e mesmo conteúdo, com e sem animação.
2. **Movimento informativo x ornamental**: revelação que ordena versus animação sem função.
3. **Promessa alinhada**: compare variantes coerentes, mantendo o mesmo conteúdo-fonte; não publique deliberadamente uma variante que contradiga a legenda.
4. **Densidade**: mesmo conteúdo com menos texto no GIF e o detalhe na legenda, versus o contrário.
5. **Fidelidade factual**: mantenha a mesma fonte e altere apenas a forma de expressar contagem/escopo para medir compreensão; não teste afirmações sabidamente falsas.

Compare dentro de perfis e temas semelhantes, controlando idade do post, data e horário. Registre alcance/impressões, início e conclusão da visualização, duração ou progressão no GIF, cliques, salvamentos, comentários e reposts. Se a pergunta for compreensão, acrescente uma pergunta de lembrança ou um teste curto. Para atenção visual, use uma medida apropriada; não trate reações ou legibilidade por inspeção como atenção.

Registre o resultado na pasta de QA da peça e não tome decisão com uma amostra de uma ou duas peças.

## Critérios de movimento e composição (v1.2.0)

| # | Critério | Passa quando |
|---|---|---|
| M1 | Suavidade | em quadros consecutivos o movimento é contínuo; não há troca seca de estado |
| M2 | Loop fecha | o último quadro encaixa no primeiro; nenhum ciclo tem salto no reinício |
| M3 | Taxa | 10 quadros por segundo, ou a taxa menor com aviso na entrega |
| M4 | Vídeo integrado | o alfa aparece correto: sem retângulo de fundo e sem borda do vídeo original |
| M5 | Contagem sem tremor | os dígitos têm largura fixa e o número sobe sem saltos |
| C1 | Título em duas linhas | o título não ocupa três linhas na prévia |
| C2 | CTA equidistante | o botão está centralizado e à mesma distância do conteúdo e do rodapé |
| C3 | Tamanho do arquivo | dentro do limite adotado (5 MB), medido no arquivo final |
