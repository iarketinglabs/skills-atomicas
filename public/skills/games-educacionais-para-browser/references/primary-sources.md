# Fontes primárias e limites de uso

Esta lista orienta verificações. Uma fonte oficial confirma o que a organização documenta ou especifica; não prova por si só qualidade pedagógica, desempenho real ou adequação a todos os projetos. Consulte versões atuais quando o facto puder mudar.

## Aprendizagem e interação

- [Bret Victor — Explorable Explanations](https://worrydream.com/ExplorableExplanations/) e [Ladder of Abstraction](https://worrydream.com/LadderOfAbstraction/): princípios e exemplos de conteúdo manipulável.
- [Nicky Case — How I Make an Explorable Explanation](https://blog.ncase.me/how-i-make-an-explorable-explanation/): relato de processo de design. Não é uma comparação controlada entre jogos e outras formas de instrução.
- [Paas e Sweller — Implications of Cognitive Load Theory for Multimedia Learning](https://www.cambridge.org/core/books/abs/cambridge-handbook-of-multimedia-learning/implications-of-cognitive-load-theory-for-multimedia-learning/DEC5A454FBC527B7BD42FC49DC331698): enquadramento de desenho; a aplicação depende do conhecimento prévio, tarefa e meio.
- [Jesse Schell — The Art of Game Design](https://www.oreilly.com/library/view/the-art-of/9781466598645/): vocabulário e métodos de design de jogos, não uma regra empírica universal.

## Browser, gráficos e testes

- [W3C WebGPU](https://www.w3.org/TR/webgpu/) e [Khronos WebGL 2](https://registry.khronos.org/webgl/specs/latest/2.0/): especificações; verifique implementação por navegador, sistema e hardware.
- [MDN WebGL best practices](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices): recomendações para WebGL; valide gargalos com a cena e hardware reais.
- [Playwright visual comparisons](https://playwright.dev/docs/test-snapshots): testes visuais; capturas não são automaticamente métricas de desempenho.
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/): referência de acessibilidade web; determine critérios aplicáveis e complemente com testes de uso.

## IA no browser

- [ONNX Runtime Web](https://onnxruntime.ai/docs/tutorials/web/) e [Transformers.js](https://huggingface.co/docs/transformers.js/index): capacidades documentadas para inferência no browser. Confirme compatibilidade e requisitos de cada modelo e backend.
- Para geradores de código, imagem, 3D e áudio, consulte as condições oficiais específicas de ferramenta, plano, modelo, dependências e saída no momento de uso. Não generalize uma licença entre produtos.

## Princípio de evidência

As duas bases de pesquisa usadas na conceção desta skill não sustentam uma conclusão universal de que IA reduz custo total mantendo qualidade. Também não sustentam um vencedor universal para 2D/3D, engine, WebGPU/WebGL, estilo visual ou limites de performance. Uma trata ganhos agregados de IA como hipótese não confirmada; a outra descreve ganhos em tarefas estreitas, mas mantém qualidade, integração e custo global como dimensões que precisam de validação. A skill segue a leitura mais cautelosa: compare a mesma tarefa com um baseline, registe retrabalho e qualidade separadamente, e verifique a adequação no projeto real.

As fontes de design explorável apoiam padrões de interação e representação, mas não demonstram superioridade universal sobre texto, demonstração ou prática guiada. Engajamento e aprendizagem devem ser medidos separadamente.
