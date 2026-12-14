# Fundamentos perceptuais

**Pergunta que esta referência responde:** qual propriedade visual o leitor decodifica com mais precisão, e como o desenho ajuda ou atrapalha essa leitura?

**Níveis de evidência usados nesta skill**

- **E1:** norma ou medição empírica reproduzível.
- **E2:** documentação oficial ou benchmark com método declarado.
- **E3:** artigo revisado por pares ou estudo com dados.
- **E4:** relato de prática com autoria identificada, sem dados controlados.
- **E5:** opinião ou convenção de projeto.

## 1. Semiologia gráfica

Jacques Bertin (1967) descreveu como relações de uma tabela de dados se traduzem em variações visuais. O plano tem duas dimensões de posição. Sobre ele, há seis variáveis retinianas: tamanho, valor (luminosidade), textura, cor, orientação e forma.

Nem todas expressam o mesmo tipo de informação. Tamanho e valor sugerem ordem. Forma e matiz expressam identidade sem ordem natural. Escolha a variável pelo tipo de dado que ela carrega. [E3]

## 2. Ranking de precisão para leitura quantitativa

Cleveland e McGill (1984) mediram a precisão com que pessoas leem valores em tarefas elementares. Heer e Bostock (2010) replicaram o experimento com crowdsourcing e confirmaram a ordem. Da mais precisa para a menos precisa:

1. posição em escala comum;
2. posição em escalas não alinhadas;
3. comprimento, direção e ângulo;
4. área;
5. volume e curvatura;
6. sombreamento e saturação de cor.

**Limite do ranking.** Ele mede a precisão de julgar a razão entre pares de valores. Não mede velocidade de leitura de padrões globais, memorização, legibilidade em telas pequenas ou engajamento. Use-o para a métrica decisória, não como regra única de desenho. [E3]

**Consequência prática.** Coloque a métrica que decide a leitura em escala comum (barras alinhadas, pontos ou linhas). Evite área, volume ou ângulo isolado quando a comparação precisa for o objetivo.

## 3. Canais de magnitude e de identidade

Tamara Munzner (2014) organiza os canais em dois grupos:

| Grupo | Serve para | Canais |
|---|---|---|
| Magnitude | Atributos ordenados e quantitativos | posição, comprimento, inclinação, área, luminância, saturação, volume |
| Identidade | Atributos categóricos sem ordem | região espacial, matiz, movimento, forma |

Consequências:

- Matiz não tem ordem perceptual. Não use escala de cores de matiz para representar quantidade.
- Luminância e saturação são canais de magnitude, mas perdem precisão em telas, impressão e para pessoas com deficiência de visão de cores. Ver `05-cor-e-acessibilidade.md`.
- Movimento como identidade chama atenção, mas é inacessível em mídia estática. Não use movimento como único sinal.

## 4. Atributos pré-atentivos

Atributos como cor contrastante, orientação, tamanho, forma simples e movimento são detectados em paralelo, em menos de cerca de 200 a 250 milissegundos, quando aparecem sozinhos (Healey e Enns, 2012). [E3]

- "Pré-atentivo" não significa ausência de atenção. Significa seleção paralela e rápida de um atributo.
- Quando a tarefa exige combinar dois atributos (por exemplo, achar um círculo vermelho entre círculos azuis e quadrados vermelhos), a busca fica serial e lenta.

**Consequência prática.** Use destaque (uma cor, um tamanho maior) para um único elemento que a mensagem precisa. Dois ou três destaques concorrentes anulam o efeito.

## 5. Agrupamento e comparação

Os princípios da Gestalt (proximidade, similaridade, fechamento, boa continuidade, destino comum e região comum) organizam a leitura. Franconeri et al. (2021) resumem a força relativa dos sinais de agrupamento em gráficos de dados: linhas conectando elementos agrupam mais que proximidade, que agrupa mais que cor, que agrupa mais que forma. [E3]

Consequências:

- Em barras agrupadas, a proximidade ou a cor define quais pares o leitor compara primeiro.
- Elementos que não devem ser comparados não devem compartilhar cor, linha ou proximidade.
- Alinhe elementos que a comparação exige e separe os que não devem ser comparados.

Comparações entre partes distantes da tela são lentas e serialmente limitadas. Reduza essa distância: rotule diretamente, alinhe no mesmo eixo, ou use pequenos múltiplos com a mesma escala. [E3]

## 6. Três armadilhas recorrentes

**a) Ilusão da distância perpendicular (ilusão do seno).** Duas curvas inclinadas com diferença vertical constante parecem se aproximar ou afastar. O olho mede a menor distância perpendicular entre as linhas, não a diferença no eixo y (Day e Stecher, 1991; VanderPlas e Hofmann, 2015). [E3]
*Correção:* plote a diferença (y₂ − y₁) em um gráfico próprio, alinhado a zero.

**b) Viés dentro da barra.** Quando a barra mostra uma média, leitores julgam valores dentro da barra como mais prováveis que valores equidistantes fora dela (Newman e Scholl, 2012). [E3]
*Correção:* para médias, use pontos com intervalo ou a distribuição. Barra cheia é adequada para contagens acumuladas e totais.

**c) Comparação serial lenta.** Ver seção 5.
*Correção:* rótulo direto, alinhamento e destaque de um subconjunto.

## 7. Práticas

1. Coloque a métrica decisória em escala comum (barras alinhadas, pontos ou linhas).
2. Quando a mensagem é a distância entre duas séries, plote a diferença.
3. Para médias, mostre intervalo ou distribuição, não barra cheia.
4. Use agrupamento para dizer ao leitor o que comparar, e separe o que não deve ser comparado.
5. Use um único destaque por gráfico, sobre contexto neutro.

## 8. Limites

- Os rankings foram medidos com participantes familiarizados com convenções gráficas ocidentais. Teste com o seu público quando ele for diferente.
- Otimizar só a precisão elementar pode sacrificar memorabilidade, engajamento ou redundância para acessibilidade. Decida pela tarefa do leitor.

## 9. Lacunas

- Vieses perceptuais em telas estreitas e com leitura fragmentada têm evidência menos madura.
- A interação entre ilusões clássicas e resumos automáticos gerados por IA ao lado do gráfico ainda é pouco estudada. Ver `08-ia-na-producao-visual.md`.
