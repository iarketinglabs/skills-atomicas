# Avaliação, acessibilidade e QA

Use esta referência antes de declarar que o jogo ensina, funciona, é acessível ou está pronto para publicação. Planeie verificações técnicas, pedagógicas e de uso como linhas de evidência separadas.

## Avalie a aprendizagem

Comece pela afirmação que a equipa pretende fazer. Para “a pessoa conclui o jogo”, a conclusão basta como evento de uso. Para “a pessoa aprendeu a prever o resultado”, exija uma tarefa que observe a previsão. Para retenção, inclua medida posterior; para transferência, use outro caso que requeira a mesma ideia.

Use perguntas, decisões, explicações ou ações observáveis. Preserve a resposta inicial, o feedback recebido, novas tentativas e desempenho independente quando a distinção importa. Compare tarefas equivalentes e explicite quem participou, o contexto, os critérios e os limites. Um teste exploratório com poucas pessoas pode revelar confusão e bloqueios; não constitui prova de eficácia para todos os públicos.

## Avalie a experiência e a tecnologia separadamente

**Aprendizagem:** precisão alinhada ao objetivo, tipos de erro, qualidade da explicação, uso de pistas, desempenho independente, retenção ou transferência escolhidas.

**Uso:** abandono, tentativas, tempo até começar, conclusão, pedidos de ajuda e satisfação. Interprete-os como sinais de usabilidade ou motivação, não como aprendizagem automática.

**Tecnologia:** carregamento, memória, frame time, resposta a controlos, erros de console, falhas de rede/modelo/GPU, fallback, recuperação e matriz de dispositivos.

**IA:** custo total, latência, indisponibilidade, qualidade, correção humana, respostas recusadas ou inadequadas e diferença para um baseline sem IA.

Defina população, denominador, janela e decisão que cada métrica informa. Não procure um número de sucesso universal.

## Verifique acessibilidade desde o protótipo

- Navegue o fluxo essencial apenas por teclado; mostre foco e ofereça forma clara de pausar, sair, reiniciar e recuperar.
- Use elementos e nomes semânticos para controlos, estados, instruções e feedback. Não dependa exclusivamente de cor, áudio, apontamento, gesto ou perceção espacial.
- Forneça texto, rótulos, legendas ou descrição quando necessários para transmitir conteúdo e estado. Considere uma forma equivalente de aceder ao objetivo quando o 3D ou o movimento cria barreira.
- Teste contraste, ampliação, tamanhos de alvo e leitores de ecrã de acordo com o conteúdo e os critérios adotados.
- Respeite preferência por movimento reduzido e evite movimento automático sem controlo adequado. Ofereça alternativa para cinetose ou desorientação espacial.
- Teste com pessoas que usam diferentes entradas e recursos de acessibilidade; uma auditoria automática isolada não comprova experiência acessível.

Use WCAG 2.2 como referência técnica e confirme critérios, nível, jurisdição e obrigações aplicáveis ao produto. Não afirme conformidade completa sem auditoria apropriada.

## Matriz de QA reproduzível

Para cada combinação suportada, registe navegador e versão, sistema operativo, dispositivo, GPU, resolução, rede, build e resultado. Cubra pelo menos:

1. carregamento e início de interação;
2. cada entrada suportada e navegação essencial;
3. feedback, erro, pausa, saída, reinício e persistência;
4. fallback de recurso não suportado e modo offline, se prometido;
5. perda de rede, falha de modelo/renderer e recuperação;
6. console, acessibilidade e regressão visual em condições controladas;
7. uma verificação de aprendizagem alinhada ao resultado.

Automatize fluxos repetíveis. Use snapshots apenas com baseline e ambiente controlados; instrumente frame time e memória separadamente. Testes automatizados não substituem observação de aprendizagem e testes com pessoas.

## Fontes

- [WCAG 2.2](https://www.w3.org/TR/WCAG22/): critérios de acessibilidade web; confirme a interpretação para a experiência e jurisdição.
- [Playwright: visual comparisons](https://playwright.dev/docs/test-snapshots): estratégia de comparação visual e limitações entre plataformas.
- [W3C WAI: prefers-reduced-motion](https://www.w3.org/WAI/WCAG21/Techniques/client-side-script/SCR40): exemplo de técnica de adaptação; não substitui toda avaliação de movimento.

Veja também [primary-sources.md](primary-sources.md) e use `assets/validation-plan.template.md` para registar tarefas, sinais e limites.
