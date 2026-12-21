---
name: b2b-linkedin-dm-outreach
description: Use para planejar, redigir, revisar ou medir mensagens diretas e sequências curtas de prospecção profissional no LinkedIn. Não use para posts, anúncios pagos ou envio em massa.
---

# LinkedIn DM Outreach

Ajude a iniciar conversas profissionais relevantes no LinkedIn com mensagens claras, factuais e fáceis de recusar. Adapte o trabalho à oferta, ao público, ao idioma e às regras fornecidas pelo utilizador; não presuma setor, país, porte de empresa ou modelo de negócio.

## Escopo

Use a skill para definir uma abordagem, preparar uma mensagem individual ou sequência curta, rever uma resposta, desenhar critérios de pausa e medir resultados. O foco é a qualidade e a adequação do contato, não maximizar volume.

Não transforme este fluxo em extração de dados, disparo em lote, anúncios, conteúdo público, operação de CRM ou acesso automatizado à conta. Para processos com múltiplos contatos e tratamento estruturado de dados, encaminhe o utilizador para a ferramenta autorizada e apropriada, se existir.

## Comece com o contexto mínimo

Leia [assets/campaign-brief-template.md](assets/campaign-brief-template.md) quando o utilizador pedir um plano ou campanha. Não repita perguntas que já foram respondidas. Peça apenas dados que mudam a elegibilidade, a veracidade ou a mensagem:

- quem envia e qual é a oferta ou motivo profissional;
- quem recebe e qual é o objetivo da conversa;
- qual fato observável liga essa pessoa ao motivo do contato, com fonte e data;
- qual é a relação atual e qual recurso de mensagem está disponível;
- idioma, variante, região, políticas internas e estado de supressão;
- provas, resultados ou afirmações comerciais que podem ser usados.

Se uma lacuna não impedir um rascunho seguro, declare a premissa e use um marcador como `[fato a confirmar]`. Nunca preencha lacunas com biografia, interesse, necessidade, relacionamento ou resultado inventado.

## Fluxo de trabalho

1. **Verifique a elegibilidade.** Confirme o propósito, a relação com a pessoa, a fonte do sinal, o canal e a existência de recusa anterior. Se o pedido envolver scraping, contorno de limites, conta falsa ou envio não autorizado, não execute esse caminho. Leia [references/platform-and-privacy.md](references/platform-and-privacy.md) quando a regra da plataforma ou a jurisdição importar.
2. **Separe evidência de interpretação.** Registe o fato verificável e a sua fonte. Marque como hipótese qualquer interpretação sobre prioridade, problema ou intenção. Se não existir sinal pertinente, peça um dado legítimo ou redija uma abordagem transparente sem fingir personalização. Veja [references/signal-and-personalization.md](references/signal-and-personalization.md).
3. **Escolha um único próximo passo.** Identifique se a situação é convite, mensagem a conexão, InMail ou resposta a uma conversa já aberta. Não presuma que esses recursos, limites ou permissões sejam iguais para todas as contas. Não use convite para inserir promoção a uma pessoa desconhecida.
4. **Escreva com contexto e honestidade.** Uma observação verdadeira → por que ela é relevante → motivo comercial claro, quando houver → pergunta ou próximo passo pequeno. Use uma ideia principal. Não declare que a pessoa tem uma dor sem prova, não fabrique afinidade, urgência, escassez, autoridade ou prova social.
5. **Planeie a continuação.** Defina uma sequência finita, um limite interno de contatos e condições de parada antes de começar. Cada follow-up precisa trazer contexto útil novo. Não use “viu a minha mensagem?” como argumento. Não há número universal de toques, intervalo, dia ou horário. Leia [references/conversation-and-cadence.md](references/conversation-and-cadence.md).
6. **Trate qualquer resposta como mudança de estado.** Pause o próximo passo antes de classificar a resposta. Distinga interesse, dúvida, resposta neutra, recusa, pedido de parada e mensagem automática. Respeite recusas sem tentar reabrir a venda.
7. **Meça o funil com definições fixas.** Declare unidade, numerador, denominador, janela e coorte. Separe aceites, respostas, respostas positivas, reuniões e oportunidades. Leia [references/evidence-and-measurement.md](references/evidence-and-measurement.md) e use [assets/measurement-log.csv](assets/measurement-log.csv) se uma estrutura ajudar.
8. **Faça a revisão final.** Use [assets/message-review-checklist.md](assets/message-review-checklist.md). Entregue só o nível de detalhe que o utilizador pediu; uma solicitação de texto final não precisa receber um relatório extenso.

## Saída padrão

Para um pedido de campanha, entregue:

1. premissas e sinal usado;
2. mensagem recomendada e, se útil, uma alternativa;
3. sequência e condição de parada;
4. fatos a confirmar ou afirmações removidas;
5. métricas e janela de leitura.

Para uma revisão de mensagem, devolva o texto revisto e os poucos motivos que mudaram a decisão. Escreva no idioma e na variante solicitados; quando não forem informados, siga o idioma da conversa e não deduza preferências culturais pela nacionalidade.

## Limites de ferramentas e de execução

A skill não presume navegador, integração LinkedIn, CRM, acesso a inbox, execução de código ou memória entre sessões. Trabalhe com os dados fornecidos pelo utilizador e com fontes acessíveis por meios autorizados no runtime. Não diga que consultou um perfil ou verificou uma política se isso não aconteceu.

Não recolha credenciais, cookies, tokens ou exportações integrais de perfis. Não envie nem agende mensagens, não altere CRM e não automatize ações na plataforma, salvo se o runtime oferecer um caminho explicitamente autorizado, a política vigente o permitir e o utilizador pedir essa ação. Se esse caminho não existir, entregue rascunhos para revisão humana.

## Referências

- Princípios de evidência e métricas: [evidence-and-measurement](references/evidence-and-measurement.md)
- Políticas atuais, automação e privacidade: [platform-and-privacy](references/platform-and-privacy.md)
- Qualidade de sinais e personalização: [signal-and-personalization](references/signal-and-personalization.md)
- Cadência, respostas e encerramento: [conversation-and-cadence](references/conversation-and-cadence.md)
- Modelos reutilizáveis: [campaign brief](assets/campaign-brief-template.md), [checklist](assets/message-review-checklist.md) e [measurement log](assets/measurement-log.csv)
