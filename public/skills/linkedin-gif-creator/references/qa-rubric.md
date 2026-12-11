# QA e rubrica visual

Revise o roteiro, o arquivo renderizado e todos os frames antes de entregar. O lint automatiza estrutura; a leitura visual continua sendo necessária.

## 1. Lint do roteiro

Comando: `python scripts/lint_spec.py roteiro.json [--caption legenda.txt]`.

Leia erros e avisos. `cta.kind: "none"` é válido quando a peça não pede uma ação. Lint aprovado não confirma legibilidade, exatidão factual, compreensão, atenção ou desempenho.

O lint confere apenas as regras codificadas para o spec e os campos de caption que foram fornecidos. Compare manualmente fatos, contagens, nomes, ordem, escopo e promessa com a fonte e com a arte.

## 2. Render e QA do arquivo

Comandos:

```text
python scripts/render_gif.py roteiro.json --out PASTA
python scripts/qa_gif.py PASTA/nome.gif
```

Corrija auditoria de layout, transbordo, fonte abaixo dos padrões do renderer, tamanho fora dos limites locais ou GIF ilegível. Esses parâmetros são convenções do pacote e não garantias do LinkedIn.

O QA cria `preview-360.png`, `preview-final-360.png`, `contact-sheet.png` e folhas adicionais paginadas quando necessário. `qa-report.json` lista a cobertura de frames em cada folha. Confirme que o intervalo de folhas cobre todos os frames sem lacunas e abra cada folha na ordem indicada.

## 3. Rubrica visual

Marque cada item como **passa**, **ajustar** ou **falha**. Registre evidência visível e mantenha interpretação separada.

| # | Critério | Passa quando |
|---|---|---|
| 1 | Promessa e título | O primeiro estado orienta sobre o tema e título não depende da legenda. |
| 2 | Título e subtítulo | Hierarquia clara; as duas frases se complementam. |
| 3 | Organização | A sequência, grade, comparação, interface ou outra forma corresponde ao conteúdo. |
| 4 | Densidade por estado | É possível identificar quanto texto coexiste e quanto tempo cada estado permanece. |
| 5 | Contagem de caracteres | Estados estão agrupados; contagem e método estão registrados, sem contar repetição por frame. |
| 6 | Leitura móvel | Título e menor detalhe indispensável são verificados separadamente a 360 px ou na escala prevista. |
| 7 | Espaço negativo e scaneabilidade | Agrupamento, respiro e caminho de leitura permanecem claros. |
| 8 | Ícones e logos | Elementos são legíveis, coerentes, necessários ou autorizados. |
| 9 | Movimento | A função está identificada e o ritmo permite acompanhar o conteúdo. |
| 10 | CTA e UI | Quando existir CTA, ela é distinguível de controles da interface e não conflita com a legenda. Ausência de CTA é aceitável. |
| 11 | Valor e didática | A peça mostra a informação ou a relação prometida com fidelidade à fonte. |
| 12 | Identidade | Tema, cores, fontes, textura e assinatura seguem os dados fornecidos ou a opção neutra declarada. |
| 13 | Fidelidade factual | Números, nomes, ordem, escopo e alegações coincidem com a fonte. |
| 14 | Fecho e reinício | Conteúdo final, pausa e transição de retorno foram examinados. |

Bloqueie a entrega se a cobertura de frames estiver incompleta, se informação indispensável não puder ser lida na experiência prevista, se houver erro factual ou se o GIF renderizado falhar. Ajustes estéticos não precisam imitar um único design system.

## 4. Limites da inspeção

A prévia de 360 px é uma convenção de inspeção, não um teste com pessoas. Ela não mede atenção, compreensão, retenção ou acessibilidade. Um padrão visto em posts selecionados não prova que ele causou score, leitura ou conversão. Engajamento não substitui uma medida apropriada para a pergunta da avaliação.

Para comparação de variantes, mude uma variável de cada vez, preserve a fidelidade factual e registre o público, a janela e as métricas adequadas. Não declare um vencedor de atenção com base somente em reações ou inspeção visual.