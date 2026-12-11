# Análise visual frame a frame e contagem de texto

Use esta referência para revisar um GIF existente ou auditar uma peça renderizada. Em modo visual-only, examine somente o arquivo visual. Exclua caption/post copy, comentários, descrição da publicação e qualquer conteúdo externo ao GIF.

## Preparar a revisão

1. Registre nome do arquivo, dimensão, duração, número de frames, taxa/tempos por frame quando disponíveis e o método usado para abrir a animação.
2. Gere a QA local com `python scripts/qa_gif.py arquivo.gif`. Abra as prévias inicial e final em 360 px e todas as folhas de contato listadas no relatório.
3. Confirme que as folhas cobrem todos os frames em ordem. Percorra também a animação em velocidade normal e em avanço controlado para notar transições e mudanças sutis.
4. Agrupe frames consecutivos que mantêm o mesmo estado semântico. Registre os intervalos e inspecione as transições separadamente. Movimento de pixels sem troca de conteúdo pode ser descrito uma vez junto da função e do ritmo.

Não trate uma seleção de frames, a primeira tela ou o último quadro como análise completa do GIF.

## Contar caracteres por estado

Para cada estado textual diferente:

1. Reúna texto visível: título, subtítulo, rótulos, valores, corpo, assinatura, logo com letras e texto da UI.
2. OCR é rascunho. Confira a transcrição no frame e marque palavras ou caracteres incertos como ilegíveis, faixa estimada ou confiança baixa.
3. Normalize espaços repetidos para um espaço e remova espaços nas extremidades. Conte pontos de código Unicode, incluindo espaços entre palavras e pontuação. Declare essa convenção no relatório.
   No renderer, texto com opacidade efetiva acima de 1% também entra durante fades; isso mede presença renderizada, não legibilidade. Avalie contraste, tamanho e duração separadamente.
4. Registre o intervalo de tempo e frames, transcrição ou resumo, contagem, método e confiança.
5. Conte o mesmo texto persistente uma vez dentro do estado. Se desaparecer e retornar, registre intervalos separados ou identifique o retorno.
6. Separe texto feito para a peça de texto incidental da interface quando possível. Se a segmentação não for segura, informe que o total inclui ambos.
7. Um contador ou campo numérico que muda só de valor pode ser anotado como padrão e faixa, com quantidade de caracteres visível por variante. Não produza uma linha para cada incremento se isso não ajudar a entender a leitura.

O relatório do renderer fornece a contagem exata do texto presente no DOM por estado. É uma contagem do spec renderizado, não OCR: texto dentro de screenshot, vídeo, canvas, imagem ou ilustração não é contado pelo script. O contador dinâmico pode ser apresentado como campo e faixa. Para GIF existente, o QA não executa OCR; conte a partir da transcrição OCR revisada e dos estados inspecionados. Em GIF de produto, separe nomes de campos, menus, notificações, controles e botões da interface da mensagem editorial do post.

## Rubrica visual

Use `assets/templates/visual-review-template.md`. Avalie por evidência observável:

- **Título e subtítulo:** promessa, orientação inicial, tamanho e relação entre as frases.
- **Organização:** sequência, lista, comparação, framework, grade, gráfico, demonstração de UI, declaração, humor ou metáfora; a forma precisa atender ao conteúdo.
- **Densidade:** quantidade de caracteres por estado, quantidade simultânea de elementos e duração de leitura. Contagem descreve volume, não qualidade ou compreensão.
- **Ícones e logos:** se localizam significado, são legíveis, coerentes e autorizados; sinais decorativos podem competir com a informação.
- **Movimento:** revelação, operação, navegação, comparação ou expressão. Um realce pode chamar o olhar sem explicar a relação.
- **CTA:** diferencie convite ao público de botão/ação dentro de uma UI. Ausência de CTA é aceitável.
- **Conteúdo e didática:** valor para o público, clareza das relações, ordem, exemplo e fidelidade factual.
- **Identidade:** sistema de cores, tipografia, textura, forma dos elementos, consistência e assinatura; examine apenas ativos fornecidos/autorizados.
- **Espaço negativo e escaneabilidade:** agrupamento, ritmo, ponto focal e caminho do olhar.
- **Leitura móvel:** avalie o título e o menor detalhe indispensável separadamente. Detalhes, URLs, rótulos e mini-cards podem ficar ilegíveis mesmo quando o título funciona.
- **Loop:** informação final, tempo para leitura, pausa e transição de retorno.

Registre primeiro o que é diretamente visível; depois marque interpretação ou hipótese. Inspecionar uma peça não mede atenção, compreensão, retenção, acessibilidade ou desempenho. Uma prévia de 360 px é uma convenção de inspeção, não um teste de usabilidade.
