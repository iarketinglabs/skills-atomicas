# Experiência 3D, câmara e game feel

Use esta referência quando a aprendizagem envolver espaço, movimento, orientação, exploração ou uma linguagem visual 3D. Não torna 3D, estilo toon, mundo aberto ou scroll controlado requisitos da skill.

## Justifique a dimensão espacial

Escolha 3D se mudar o ponto de vista, manipular profundidade/escala, mover-se num espaço ou observar relações espaciais ajudar a aprender. Se a mesma tarefa funcionar com formas, tabelas, texto ou um modelo 2D, compare ambos antes de assumir o custo de 3D.

Para um mundo explorável, comece com poucos objetos e sistemas locais que revelem a relação que se quer ensinar. “Micro mundo” descreve a densidade de interações significativas, não um mapa geográfico pequeno ou uma promessa de mundo aberto. Não simule sistemas que não alterem a decisão, feedback ou evidência de aprendizagem.

## Desenhe game feel como sistema

Game feel nasce da combinação entre resposta à entrada, movimento, tempo, câmara, áudio, feedback e estado do mundo. Partículas, tremor, easing ou efeitos sonoros isolados não demonstram uma boa experiência. Primeiro torne a ação legível e previsível; depois ajuste os sinais para reforçar causa e consequência.

Para cada ação principal, confira:

- o jogador percebe o que pode fazer;
- a resposta chega no momento esperado e mostra o resultado;
- o movimento ajuda a ler intenção e estado;
- áudio, cor e animação acrescentam sinal sem esconder a informação;
- erro, pausa, saída e reinício preservam orientação e agência.

## Use linguagem visual a serviço da leitura

Cel/toon shading é uma escolha de renderização não fotorrealista, não um filtro definido por contorno preto. Bandas de iluminação, silhueta, paleta, materiais e contraste podem cumprir funções diferentes. Teste o protótipo na distância, tamanho e dispositivos de uso. Não transplante um estilo de outro jogo nem fixe valores universais de banda, Fresnel, draw calls ou geometria sem validação.

## Diferencie projeções e transições

Perspectiva faz objetos distantes parecerem menores; ortográfica mantém escala aparente sem depender da distância. Uma vista “isométrica” só é geometricamente isométrica quando a projeção preserva a relação correspondente; uma câmara inclinada pode apenas aproximar a aparência. Um dolly zoom mantém aproximadamente o tamanho de um alvo ao mudar distância e campo de visão, enquanto altera a perspetiva do fundo. Não o descreva como conversão para projeção ortográfica.

Escolha a câmara pelo que o jogador precisa comparar ou prever. Se a projeção mudar durante o jogo, mantenha referência de orientação, posição do jogador e alvo visível, teste transições e ofereça retorno previsível ao controlo normal. Uma câmara híbrida é uma solução de design para uma tarefa concreta, não um padrão obrigatório.

## Combine sequência guiada e controlo livre com clareza

Se o scroll organizar uma sequência, mantenha uma forma visível de pausar, sair ou continuar a navegar. Quando o jogador toma controlo manual, não deixe o scroll continuar a mover a câmara sem indicação. Um modelo simples de estados pode separar “guiado”, “livre” e “transição”; implemente-o apenas se resolver conflito real de entrada.

Não capture ou bloqueie uma entrada essencial sem alternativa. Preserve teclado, foco, pausa, saída e opção que reduza movimento não essencial. Forneça uma forma alternativa de receber o conteúdo e demonstrar aprendizagem quando uma câmara móvel ou espaço 3D cria uma barreira.

## Referências

- Steve Swink, [Game Feel](https://shop.elsevier.com/books/game-feel/swink/978-0-12-374328-2): referência sobre resposta, movimento e perceção em jogos.
- Jesse Schell, [The Art of Game Design](https://www.oreilly.com/library/view/the-art-of/9781466598645/): quadro de design de jogos; use como lente, não como norma empírica.
- Glenn Fiedler, [Fix Your Timestep!](https://gafferongames.com/post/fix_your_timestep/): detalhes de timestep e relação entre simulação e renderização; um timestep fixo sozinho não garante determinismo.
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/): critérios de acessibilidade web, inclusive movimento e operabilidade; confirme o critério aplicável à experiência.
