---
name: games-educacionais-para-browser
description: Planeia, desenvolve ou revê jogos educacionais executados no navegador quando há um objetivo de aprendizagem observável e uma experiência interativa. Use para transformar objetivos em mecânicas, escolher arquitetura web, aplicar IA na produção ou no jogo e validar aprendizagem, acessibilidade, compatibilidade e desempenho. Não use para jogos sem propósito educacional nem para materiais sem interação lúdica.
metadata:
  short-description: Projeta, constrói e avalia jogos educacionais para navegador com apoio de IA.
---

# Games educacionais para navegador

Transforme um objetivo de aprendizagem num jogo executável no navegador, apoiando-se em IA apenas quando ela melhorar uma tarefa definida. A skill serve a empresas, escolas, organizações sem fins lucrativos e criadores independentes. Não pressupõe disciplina, idade, stack, orçamento, jurisdição ou modelo de negócio.

## Quando usar

Use ao conceber, construir, prototipar ou avaliar um jogo educacional para navegador, inclusive quando a IA vai ajudar a criar código, texto, imagem, 3D, áudio, testes ou conteúdo em runtime. Responda de forma mais curta a uma dúvida pontual; use o fluxo completo para um projeto ou revisão.

## Comece pelo contexto

Identifique o que já se sabe sobre:

- quem vai jogar, conhecimentos prévios, idioma e condições de acesso;
- o que a pessoa deve conseguir explicar, prever, decidir ou fazer depois;
- onde o jogo será usado, em que navegadores e dispositivos, e com que conectividade;
- duração, equipa, prazo, orçamento, stack existente e requisitos de distribuição;
- se a IA participa da produção, da experiência em runtime ou de ambas;
- requisitos de acessibilidade, privacidade, segurança, direitos e revisão.

Pergunte apenas o que altera materialmente o desenho ou a implementação. Se faltar contexto não bloqueador, declare pressupostos e avance com uma proposta provisória. Separe factos fornecidos, evidência consultada e hipóteses.

## Fluxo de trabalho

1. **Defina o resultado de aprendizagem.** Formule uma ação observável e o contexto em que será demonstrada. Ligue cada objetivo a uma tarefa de jogo e a uma evidência correspondente. Não trate diversão, tempo de sessão ou conclusão como prova de aprendizagem.
2. **Escolha a interação pelo conceito.** Identifique relações, decisões ou erros que o jogador precisa perceber. Use a simulação, narrativa, regra ou desafio que torne essa relação manipulável e legível. Comece pequeno; 3D, mundo aberto, pontuação e efeitos visuais só entram quando servem a aprendizagem ou uma necessidade explícita.
3. **Desenhe a fatia jogável.** Inclua uma situação inicial, ação do jogador, mudança observável, feedback, recuperação de erro e uma verificação de aprendizagem. Mostre o estado do sistema e reduza apoio gradualmente quando isso fizer sentido. Evite uma regra universal para a quantidade de controlos, fases ou minutos. Se usar 3D, câmara móvel, mundo explorável ou scroll guiado, consulte [experiência 3D e câmara](references/3d-experience-and-camera.md).
4. **Escolha arquitetura e stack por restrições.** Compare candidatos com o mesmo objetivo, conteúdo e carga de trabalho. Considere dispositivo mínimo, navegadores, acessibilidade, integração, autoria de conteúdo, tamanho, suporte, manutenção e fallback. Verifique a documentação atual antes de afirmar compatibilidade ou recursos de uma versão. Consulte [referências de arquitetura](references/browser-engineering.md).
5. **Defina onde a IA atua.** Separe IA usada durante a produção de inferência durante o jogo. Para cada uso, registe tarefa, dados, benefício esperado, alternativa sem IA, revisão humana, custo total, falhas e critérios de aceitação. Não presuma economia ou melhoria de qualidade. Consulte [referências de IA e proveniência](references/ai-governance.md).
6. **Implemente com comportamento recuperável.** Preserve um caminho utilizável se a rede, o modelo, a GPU ou um recurso falhar. Mantenha entrada, estado, simulação e apresentação compreensíveis e testáveis. Quando as ferramentas disponíveis permitirem, implemente a fatia e corra testes; caso contrário, entregue especificação ou código sem alegar execução.
7. **Valide separadamente.** Verifique se o jogo funciona no alvo e se a pessoa aprende o que foi definido. Teste teclado, leitor de ecrã quando aplicável, movimento reduzido, dispositivos reais, carregamento, erros, recuperação e caminhos alternativos. Métricas técnicas e de aprendizagem respondem a perguntas diferentes. Consulte [avaliação, acessibilidade e QA](references/evaluation-accessibility.md).
8. **Itere e comunique limites.** Registe hipótese, mudança, evidência, resultado e decisão seguinte. Entregue o jogo ou plano, decisões de arquitetura, pressupostos, riscos, resultados realmente observados e pendências. Não declare eficácia, cobertura, conformidade ou testes que não foram demonstrados.

## Saída para projetos completos

Adapte a profundidade ao pedido. Para um projeto, use esta estrutura:

1. objetivo e público;
2. objetivo de aprendizagem, mecânica e prova de aprendizagem;
3. loop jogável e escopo da primeira versão;
4. arquitetura, stack e matriz de navegadores/dispositivos;
5. usos de IA, alternativas, direitos e controlos;
6. plano de avaliação pedagógica, QA e acessibilidade;
7. riscos, pressupostos e decisões em aberto.

Use os modelos em `assets/` quando ajudarem a equipa a implementar ou avaliar. Leia apenas as referências relevantes ao trabalho atual. A lista de fontes em [primary-sources.md](references/primary-sources.md) explica que tipo de afirmação cada fonte pode apoiar.

## Restrições de decisão

- Não escolha uma engine, fornecedor, modelo, runtime ou formato como vencedor universal.
- Não apresente engajamento, fidelidade visual, desempenho imediato ou interação como prova isolada de retenção ou transferência.
- Não confunda inferência possível no browser com latência, custo, privacidade, qualidade ou suporte adequados ao caso.
- Não use números universais para FPS, draw calls, triângulos, tamanho do bundle, tempo de atenção, tamanho da amostra ou ganho de produtividade sem evidência adequada ao contexto.
- Não deixe uma saída de IA entrar no jogo sem verificar conteúdo, comportamento, acessibilidade, direitos e proveniência.
- Não transforme uma recomendação de acessibilidade em parecer legal. Confirme normas e obrigações atuais para a jurisdição e o público reais.
