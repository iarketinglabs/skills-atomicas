# Base de evidências para composição de GIFs em posts de LinkedIn

Esta referência resume o que se sabe sobre os GIFs que performaram bem em posts de LinkedIn, o que é só hipótese e o que a ciência adjacente sugere. Leia antes de decidir layout, densidade e movimento.

## 1. Escopo e método

- Base: análise qualitativa de GIFs de posts de LinkedIn com os maiores scores de um benchmark de engajamento (247 posts, 45 perfis, snapshot de dezembro de 2026). Cada post foi inspecionado quadro a quadro e em prévia de 360 px.
- O score é um percentil da taxa (reações + comentários + compartilhamentos) dividida pelo número de seguidores, calculado só para posts com pelo menos 7 dias. Ele **não mede** impressões, tempo de visualização, fixação ocular, compreensão nem atenção.
- Não há grupo de controle com posts medianos ou de score baixo. Os padrões descrevem o recorte de maior score; não provam o que causou o score.
- Não encontramos, nas fontes consultadas, um experimento causal que compare o mesmo conteúdo em GIF animado e estático, no feed do LinkedIn.

Consequência para a skill: os padrões abaixo são **pontos de partida testáveis**, não regras. O QA em `qa-rubric.md` e o plano de teste A/B apontam como verificar.

## 2. Rótulos usados nesta base

- **[obs]**: observado nas peças do recorte (contagens são estimativas de leitura, não medidas automáticas).
- **[ciência]**: achado de estudo adjacente, com plataforma ou desenho diferente do LinkedIn.
- **[hip]**: hipótese de transferência, a testar.
- **[eng]**: default de engenharia (legibilidade, arquivo, prazo), não padrão de mercado.

## 3. Padrões observados por dimensão

| Dimensão | O que apareceu nos GIFs de maior score | Rótulo |
|---|---|---|
| Título | Presente na maioria dos infográficos, processos e listas (cerca de 4 em 5). Fica no topo, em tamanho grande, legível sozinho. É o único texto que sobrevive à prévia de 360 px na maioria das peças. Tipos: promessa com verbo, número com tema, contraste "de X para Y", pergunta, número de destaque. | [obs] |
| Subtítulo | Em cerca de 1 de cada 4 peças. Delimita o escopo, declara o método ou quantifica o ganho. | [obs] |
| Estrutura | Fluxo numerado ou trilha (mais comum), grade de cartões, comparação em duas colunas, mapa em rede ou radial, matriz de quadrantes, cena única de humor, UI simulada, número de destaque. | [obs] |
| Nº de itens | Entre os scores mais altos de uma mesma série, 3 a 5 módulos principais dominam. Listas com 9 a 27 itens apareceram nos scores mais baixos, quase sempre com texto ilegível a 360 px. | [obs] |
| Densidade | Padrão mais frequente: "título legível, detalhe ilegível". Sobrevive a 360 px: título, subtítulo, número grande, rótulo curto, cor por categoria, CTA. Não sobrevive: descrições, links, rodapés, tabelas, capturas de desktop. Peças com texto mínimo (humor, frase única) tiveram scores altos. | [obs] |
| Ícones e logos | Logo de terceiro para reconhecer ferramenta; foto ou avatar com handle no rodapé (marca pessoal); metáfora ilustrada (árvore, montanha, escada). Emoji não apareceu dentro do GIF. Falhas recorrentes: logo que não corresponde à lista da legenda; ícone decorativo sem relação. | [obs] |
| Identidade | Fundo escuro em boa parte dos temas de tecnologia e negócios, com acento ciano, verde, laranja ou amarelo. Fundo claro ou creme também teve scores altos. Séries repetem o mesmo template: paleta, tipografia, rodapé e barra de CTA. | [obs] |
| Espaço negativo | Raro. Quando faltou, apareceu como queixa de leitura. | [obs] |
| Movimento | Revelação sequencial e destaque que percorre os itens foram comuns nas peças informativas. Ponto que percorre conexões em fluxos. Cursor em interfaces. Contadores. Scroll e digitação tiveram scores menores. | [obs] |
| Movimento x score | Infográficos densos e praticamente estáticos também tiveram scores muito altos. Movimento **não** explica o score sozinho. | [obs] |
| Loop | Quadro final com pausa de 2 s ou mais apareceu em poucas peças. Reinício em tela vazia e conteúdo que some antes do loop foram falhas citadas. | [obs] |
| CTA no GIF | Em cerca de um quarto das peças avulsas e na maioria das séries. Formas: barra "seguir" no rodapé, palavra-chave "comente X" (scores altos), botão, URL. Divergências entre CTA do GIF e da legenda apareceram em um número pequeno de casos. | [obs] |
| Conteúdo | Passo a passo (mais comum), lista curada de recursos, framework conceitual, demonstração com número, comparação, história em marcos, humor. Peças "de referência" (salváveis) e peças "de leitura rápida" coexistem. | [obs] |
| Fidelidade | Desencontros entre o GIF e a legenda (contagem de itens diferente, logo que não bate com a lista, número que muda entre quadros) apareceram em alguns posts. | [obs] |
| Formato | Retrato 4:5 (1080x1350) predominou nos scores altos. Capturas de desktop em 16:9 tiveram leitura móvel fraca. | [obs] |

## 4. O que a ciência adjacente sugere

Estudos de GIFs e animação em visualização e em redes sociais, com plataformas e desenhos diferentes do LinkedIn:

- **Animação de dados**: a animação é rápida e agradável para apresentar tendências, mas não traz a mesma precisão em tarefas de análise. Vale quando a animação revela uma mudança; não vale como substituto de uma tabela legível. [ciência] Robertson et al., 2008.
- **Data-GIFs**: movimento e looping não garantem compreensão. Contexto preservado entre quadros, estrutura e progressão importam mais do que o movimento em si. [ciência] Shu et al., 2020.
- **GIFs em redes sociais**: certos atributos visuais se associaram a curtidas e reblogs em uma plataforma específica. Isso mede engajamento naquela plataforma, não atenção. [ciência] Bakhshi et al., 2016.
- **Texto redundante sobre animação narrada**: em algumas condições educacionais, repetir na tela o que a narração já diz reduziu retenção e transferência. Hipótese para caption e texto do GIF que repetem a mesma mensagem. [ciência] Mayer, Heiser & Lonn, 2001.
- **Atenção em feeds sociais**: estudos com rastreamento ocular em feeds encontraram relações entre atenção, comprimento de texto e emojis, e diferenças entre celular e desktop. Não transformam o score do benchmark em medida de atenção. [ciência] Mayer et al., 2024; Reichstein, Dost & Galle, 2024.
- **Legibilidade e storytelling no Facebook**: contexto próximo, com plataforma e desenho distintos. [ciência] Pancer et al., 2019; Bourguignon et al., 2025.

Referências: [Shu et al., *What Makes a Data-GIF Understandable?*](https://arxiv.org/abs/2008.07227) · [Bakhshi et al., *Fast, Cheap, and Good*](https://doi.org/10.1145/2858036.2858532) · [Robertson et al., *Effectiveness of Animation in Trend Visualization*](https://doi.org/10.1109/TVCG.2008.125) · [Mayer, Heiser & Lonn, 2001](https://doi.org/10.1037/0022-0663.93.1.187) · [Mayer et al., 2024](https://doi.org/10.1177/20563051241245666) · [Reichstein, Dost & Galle, 2024](https://proceedings.emac-online.org/pdfs/A2024-119852.pdf) · [Pancer et al., 2019](https://doi.org/10.1002/jcpy.1073) · [Bourguignon et al., 2025](https://doi.org/10.1017/dap.2025.10029)

## 5. Hipóteses práticas que a skill adota

1. A primeira frase do post e o primeiro quadro prometem a mesma coisa. [hip]
2. Cada GIF tem uma função principal: demonstrar, comparar, sequenciar, quantificar ou fazer humor. [hip]
3. O movimento revela ordem ou destaca uma relação real. Movimento ornamental compete com a mensagem. [hip] + [ciência]
4. O texto dentro do GIF é curto e pertence a módulos. O detalhe vai para a legenda. [hip] + [eng]
5. Um único CTA, com o mesmo pedido na legenda. [hip]
6. Séries com template repetido ajudam a reconhecer a marca. [hip]

Estas hipóteses são o que o plano de teste em `qa-rubric.md` deve confirmar ou refutar.

## 6. O que ainda não sabemos

- Se o GIF performa melhor que um estático com o mesmo conteúdo no feed do LinkedIn.
- Se a animação é vista (autoplay e loop) em posts orgânicos. Fontes de plataforma não confirmam esse comportamento para posts orgânicos.
- Qual duração ideal de loop e quantos quadros por cena maximizam a leitura.
- Se densidade maior reduz a conclusão da visualização.

Ao reportar resultados de um GIF, separe alcance, início e conclusão da visualização, cliques, salvamentos, comentários e reposts. Score de benchmark não é atenção.
