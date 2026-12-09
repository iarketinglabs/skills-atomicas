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
| 1 | Título legível a 360 px | Lê-se sem zoom, com 1 olhar |
| 2 | Promessa clara na capa | Dá para dizer o assunto só olhando o primeiro quadro |
| 3 | Ordem de leitura | O olho segue topo → base sem precisar procurar |
| 4 | Hierarquia | Há um ponto focal por cena |
| 5 | Texto essencial legível | Nenhum rótulo ou número importante fica ilegível na prévia |
| 6 | Respiro | Há espaço entre blocos; a cena não parece cheia |
| 7 | Contraste | Texto e acento se distinguem no fundo, inclusive no estado "dim" |
| 8 | Função do movimento | Cada animação revela, destaca, compara, demonstra ou conta |
| 9 | Quadro final | O último quadro é completo e fica parado ≥ 2,5 s |
| 10 | CTA único | Só um pedido, com o mesmo verbo da legenda |
| 11 | Fidelidade | Contagem, nomes e ordem batem com a legenda |
| 12 | Identidade | Tema e tokens são os da marca (ou neutro, declarado) |
| 13 | Sem invenção | Números e logos têm fonte ou permissão |
| 14 | Acessibilidade | Não há flash rápido; a informação não depende só do movimento |

Critério reprovado em 1, 5, 9, 10 ou 11 bloqueia a entrega. Os demais geram ajuste.

## 5. Erros frequentes

- Título lindo que só se lê com zoom: encurte e aumente.
- Lista com 9 cards: a grade estoura. Divida em duas peças ou use etapas.
- Texto do rodapé concorrendo com o CTA: rodapé só tem handle e CTA.
- Cena "vazia demais": às vezes falta conteúdo, não falta cor.
- Quadro final que volta a uma tela de título sem o conteúdo: o leitor que pausou perdeu a peça.
- Legenda com um pedido diferente do GIF.

## 6. Plano de teste A/B (para medir, não para presumir)

Use quando a meta é descobrir o que funciona para a própria audiência. Mantenha tudo igual, exceto uma variável por vez:

1. **GIF x estático**: mesmo texto e mesmo conteúdo, com e sem animação.
2. **Movimento informativo x ornamental**: revelação que ordena versus animação sem função.
3. **Promessa alinhada x desalinhada**: primeiro quadro que cumpre a promessa da legenda, versus um que promete outra coisa.
4. **Densidade**: mesmo conteúdo com menos texto no GIF e o detalhe na legenda, versus o contrário.

Compare dentro de perfis e temas semelhantes, controlando data e horário. Registre: alcance e impressões, início e conclusão da visualização, cliques, salvamentos, comentários e reposts. Se a pergunta for compreensão, acrescente uma pergunta de lembrança ou um teste curto. Não trate reações como atenção.

Registre o resultado na pasta de QA da peça e não tome decisão com uma amostra de uma ou duas peças.
