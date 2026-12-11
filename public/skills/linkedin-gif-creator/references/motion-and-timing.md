# Movimento e tempo

Movimento num GIF de LinkedIn deve **fazer uma função**. Se a animação só enfeita, considere removê-la. Não há medida pública que atribua desempenho ao movimento nem mostre que animar é melhor que usar uma peça estática. Trate o movimento como escolha de comunicação a testar.

## 1. Funções aceitas do movimento

| Função | O que faz | Quando usar |
|---|---|---|
| Revelar em ordem | Itens aparecem um a um | Etapas, sequências, listas com ordem |
| Destacar | Um item ativo ganha borda; os demais escurecem | Processos com etapas a seguir |
| Comparar | A segunda coluna aparece depois da primeira | Antes e depois, duas opções |
| Quantificar | Número aparece e o rótulo entra logo depois | Um dado que muda a decisão |
| Demonstrar | Imagem ou captura recortada aparece | Mostrar um resultado concreto |
| Humor | Uma troca de estado ou uma pausa | Só em papel `declaracao` |

Sem função: animação de fundo, texto que pisca, elemento que gira sem significado, transições decorativas. Tire.

## 2. Tempos padrão (ms, no roteiro)

Os valores abaixo são os do motor. Eles estão em `scripts/scenes.py` e não precisam ser configurados, salvo `focus`, `step_ms` e `hold_ms`.

| Evento | Tempo (ms) |
|---|---|
| Início da primeira revelação | 350 |
| Intervalo entre etapas com destaque (`steps`, `focus: true`) | 700 (`step_ms`) |
| Intervalo entre cards ou etapas sem destaque | 450 |
| Segunda coluna de comparação, depois da primeira | 350 |
| Rótulo de `stat`, depois do número | 450 |
| Duração de cada fade | 220 |
| Espera de cada cena (`hold_ms`) | 1400 por padrão |
| Espera do último quadro (`loop.end_hold_ms`) | 2500 no mínimo |

Cena sem revelação (`cover`, `statement`) fica estática pelo tempo de `hold_ms`.

## 3. Ritmo e duração total

- Duração total de referência: **6 a 15 s**. É um padrão de produção do motor, não um resultado observado sobre retenção. A lint avisa fora desse intervalo e bloqueia acima de 30 s.
- Tempo de leitura [padrão de produção]: use cerca de 0,25 s por palavra visível apenas como estimativa inicial. Confira cada cena em ritmo real; se o tempo não basta para ler e entender, encurte ou divida. A lint não mede velocidade de leitura nem compreensão.
- Fade curto (220 ms) e deslocamento de 16 px. Não use transições longas nem efeitos de zoom que escondem o conteúdo.

## 4. Loop e quadro final

- **Primeiro quadro = capa completa**: título e promessa legíveis sem movimento. É o que aparece na prévia do feed.
- **Último quadro = conteúdo completo + CTA**, parado por pelo menos 2,5 s antes do reinício. O leitor que pausou precisa ver a peça inteira.
- Reinício por transição curta, não por tela vazia. Conteúdo que some antes do loop foi uma falha citada nas peças mais fracas.
- A cena final é a última da lista: o render mantém o `end_hold_ms` nela.

## 5. Acessibilidade do movimento

- Evite piscar. Não passe de 3 flashes por segundo [eng]. Não há flash no motor padrão; se você criar uma cena `image` com animação própria, confira.
- Não dependa do movimento para transmitir a informação. Cada quadro da cena final precisa ser completo.
- Movimento de texto (texto que desliza ou aparece letra a letra) pesa na leitura: prefira revelar o bloco inteiro.

## 6. Peso do arquivo

O render controla o peso assim:

- `frame_ms` padrão 100 ms (10 quadros por segundo). Quadros idênticos são unidos somando a duração.
- Paleta de 256 cores por quadro, sem dithering. Design chapado, sem gradiente e sem textura de ruído, comprime melhor e fica nítido.
- Limite de 250 quadros únicos. A lint estima quadros pelo total de duração ÷ `frame_ms`.
- Limite de tamanho de referência: **5 MB**. Fontes de terceiros citam limites de 5 a 10 MB para posts orgânicos; usamos 5 MB como teto conservador (ver `runtime-and-limits.md`).

Se o GIF passar do limite: aumente `frame_ms` para 150 ou 200, encurte as esperas, reduza cenas, ou troque uma cena animada por uma imagem estática (`image`).

## 7. Autoplay e loop no LinkedIn

Não confirmamos nas fontes consultadas se GIFs em posts orgânicos tocam automaticamente ou repetem no feed. Por isso:

- Desenhe o primeiro quadro como poster completo: a peça precisa funcionar parada.
- Antes de publicar, faça o upload em um rascunho ou em uma prévia e confirme o comportamento no seu dispositivo. Registre o resultado.
- Não escreva na legenda "o GIF se repete" ou "anime" como promessa de comportamento.

## 8. Ordem de revelação

- Topo para base, esquerda para direita. Em comparações, a coluna da esquerda primeiro.
- Em fluxos com seta, a seta acompanha o destino da revelação.
- Em cards, a ordem de leitura é a ordem do texto. Não embaralhe.

## Suavidade, ciclos e contagem (v1.2.0)

- **Taxa**: 10 quadros por segundo (`frame_ms` 100) é o padrão para movimento contínuo. Com 5 quadros por segundo o movimento aparece em degraus; use essa taxa só para reduzir o arquivo, e avise.
- **Movimento contínuo**: todo elemento animado é função da fase do ciclo, com ease (por exemplo, smoothstep `f*f*(3-2f)`) ou onda senoidal. Evite trocas secas de estado a cada N quadros.
- **Ida e volta sem salto**: para deslizar entre posições e voltar ao início sem corte no loop, use uma fase triangular (sobe e desce) em vez de uma fase em dente de serra, que volta de repente.
- **Ciclos que fecham**: `total_ms` deve ser múltiplo de `period_ms`, e cada ciclo de elemento deve dividir o período. O último quadro precisa ser o primeiro em estado.
- **Contagem animada** (um número que sobe até o valor final): ease-out cúbico (`1 - (1 - x)^3`) durante a subida; mantenha o valor; esmaeça no último segundo; reaparça em zero e recomece. Use dígitos de largura fixa (`font-variant-numeric: tabular-nums` ou equivalente) para o texto não tremer.
- **Vídeo em loop**: a duração do loop deve ser múltiplo da duração do vídeo, para o vídeo repetir inteiro. Extraia os quadros na mesma taxa do GIF (ver `runtime-and-limits.md`).
- **Degrau de atualização**: atualizar elementos em degraus reduz o arquivo, mas o movimento vira saltos. Use só como último recurso.


## Função visual do movimento

Identifique o que a animação faz: revela etapas, demonstra uma operação, navega por uma interface, compara estados, apresenta uma variação de dado ou expressa tom. Um realce em uma estrutura já completa pode orientar o olhar; não presume a relação didática se a composição não a explica. Movimento decorativo pode ser uma escolha expressiva, desde que não esconda ou concorra com informação essencial.

A taxa de quadros, a duração, a pausa final e o limite de arquivo deste renderer são convenções técnicas locais. Revise todos os frames e a transição de reinício; não trate esses valores como regras de atenção ou garantias de reprodução no LinkedIn.
