# Arquitetura e engenharia para navegador

Use esta referência ao escolher formato, stack, estrutura de execução, compatibilidade ou orçamento. Os exemplos de tecnologias são pontos de partida; verifique documentação, versões e suporte atuais antes de tomar uma decisão.

## Escolha o formato pelo trabalho de aprendizagem

Comece por uma experiência 2D, interface interativa ou visualização quando conseguir representar o conceito com clareza. Use 3D quando relações espaciais, escala, orientação, movimento, manipulação de objetos ou observação de ângulos fizerem parte do resultado de aprendizagem.

Compare as opções com a mesma fatia funcional e registe:

- navegadores, sistemas operativos, dispositivos e GPU mínimos;
- tempo de carregamento, memória, tamanho de transferência e ritmo de frames observados;
- acessibilidade, entrada por teclado/toque, leitura de conteúdo e alternativas visuais;
- pipeline de autoria, formatos de conteúdo e experiência da equipa;
- integração com a aplicação, telemetria, testes automatizados e alojamento;
- licenças, dependências, manutenção, fallback e capacidade de operar sem rede.

Não compare engines com cenas, resolução, qualidade, conteúdo, rede ou hardware diferentes. Não escolha WebGPU, WebGL, engine web, engine exportada ou framework reativo apenas por um recurso anunciado.

## Modele estado, simulação e apresentação

- Defina estados de jogo explícitos: carregamento, instrução, interação, feedback, pausa, conclusão e erro, quando aplicáveis.
- Mantenha a simulação e as regras do domínio testáveis sem depender da cena visual.
- Se a física ou a estabilidade temporal exigir passo fixo, separe o relógio de simulação da cadência de renderização e trate interpolação como apresentação. Um passo fixo, sozinho, não torna o jogo determinístico.
- Separe dados persistidos, estado transitório de interação e estado derivado da renderização conforme a arquitetura escolhida. Evite atualizações de interface de alta frequência quando uma referência direta ou store apropriada resolve melhor.
- Faça salvamento, repetição, aleatoriedade, checkpoints e reinício explícitos. A ordem de eventos, dependências, seeds e ações do jogador também afetam repetibilidade.

Não imponha uma arquitetura ECS, um motor de física, uma biblioteca de estado ou um padrão de ciclo de jogo. Use-os quando resolverem um problema que o projeto demonstra.

## Trate compatibilidade como matriz

Registe uma combinação concreta de navegador, versão, sistema operativo, dispositivo e recurso necessário. Verifique a matriz antes de implementar uma dependência de WebGPU, codec, áudio, armazenamento, pointer lock ou API de tela.

Planeie o que acontece quando o recurso não estiver disponível: renderer alternativo, versão 2D, qualidade reduzida, conteúdo estático equivalente ou mensagem de incompatibilidade com ação seguinte. Um fallback deve preservar a tarefa de aprendizagem e os controlos essenciais, não apenas esconder um erro.

Teste inicialização assíncrona, falha de GPU, perda de contexto, reentrada após suspensão e rede lenta ou ausente. Não confunda o estado de uma especificação com a disponibilidade em cada combinação real de navegador e dispositivo.

## Meça a cena real

Meça tempo até interação, carregamento de recursos, memória, frame time, pausas, resposta à entrada e comportamento durante mudanças de cena. Registe dispositivo, versão, renderer, resolução, rede e build. Um frame rate médio pode esconder travamentos e uma cena rápida num desktop pode não ser aceitável no dispositivo-alvo.

O tamanho comprimido do arquivo não equivale a memória decodificada ou VRAM. Meça texturas, formatos, mipmaps, geometria e modelos no runtime. Considere carregamento progressivo, compressão, instancing e redução de detalhe quando medições indicarem gargalo; cada técnica tem custo e trade-offs.

Não adote limites universais de draw calls, triângulos, megabytes, FPS ou duração de carregamento. Defina critérios por dispositivo e tarefa, registe como foram medidos e compare versões em condições controladas.

## Fontes técnicas

- [W3C WebGPU](https://www.w3.org/TR/webgpu/) e [Khronos WebGL 2](https://registry.khronos.org/webgl/specs/latest/2.0/): contratos das APIs; consulte também as matrizes de implementação do navegador.
- [MDN WebGL best practices](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices): boas práticas específicas de WebGL; não substitui medição no dispositivo real.
- [Playwright visual comparisons](https://playwright.dev/docs/test-snapshots): comparação visual; baselines variam por plataforma e não medem FPS ou draw calls sem instrumentação.
- Documentação oficial atual do motor ou framework selecionado: confirme versões, exportação, fallback, licenças e recursos antes de depender deles.

Consulte [primary-sources.md](primary-sources.md) para distinções entre especificação, documentação e desempenho observado.
