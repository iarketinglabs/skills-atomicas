# Reconciliação de pedidos, eventos e janelas

## Defina as tabelas antes de cruzá-las

| Registro | Uma linha por | Campos mínimos |
| --- | --- | --- |
| Resultado realizado | pedido ou oportunidade ganha | chave estável, instante de fechamento, valor, moeda, estado, devolução ou estorno |
| Interação | toque | chave do toque, chave da jornada com uso autorizado, instante, canal, campanha, clique ou visualização, evidência de origem |
| Evento de conversão | envio | ID lógico do evento, pedido associado, instante, fonte, navegador ou servidor |
| Vínculo entre conversão e jornada | associação autorizada entre resultado e jornada | chave do pedido ou oportunidade, chave da jornada, origem do vínculo, início e fim de vigência, finalidade permitida |
| Relatório de mídia | canal, período e configuração | gasto, montante reivindicado, moeda, ação, janela, base de data, tipo de interação |
| Relação entre entidades B2B | vínculo válido em uma data | chave da oportunidade, chave da conta, chave autorizada do contato, papel do contato, vigência, origem da associação |

Parta dos resultados realizados. Busque os vínculos válidos à data e à finalidade da conversão pela chave do pedido ou da oportunidade. Use a chave da jornada para localizar os toques elegíveis. Uma junção à esquerda preserva a venda sem vínculo: registre seu valor em “sem origem observada” e inclua-o no denominador de cobertura. Evite inferir a identidade por coincidência de horário ou de valor.

Fixe o grão da tabela de saída antes das junções. Vários contatos e vários toques por oportunidade multiplicam receita em uma junção direta. Calcule o valor uma vez por oportunidade e junte pesos cuja soma seja um para cada conversão elegível. Conte linhas e somas antes e depois. Em compras recorrentes, separe as jornadas por pedido ou defina reinício e reutilização do toque explicitamente.

## Audite em ordem

1. **Coorte comparável.** Escolha data de conversão ou de interação e o mesmo fuso para os lados. Padronize moeda, impostos, reembolsos, período de reconhecimento e distinção entre pedido pago, lead e compra. Uma janela longa e uma coorte recente produzem conversões ainda incompletas. Use histórico de atraso para determinar a data de corte da coorte madura.
2. **Identidade e cobertura.** Classifique observação em determinística autorizada, modelada, autorrelatada ou desconhecida. Mostre o denominador de cada cobertura e sua variação por segmento. Perda de consentimento, troca de dispositivo, remoção de parâmetros ou navegação direta podem concentrar lacunas em um canal. Não complete identidades por impressão digital do dispositivo.
3. **Duplicação técnica.** A mesma compra pode gerar dois envios por reprocessamento, atualização da página ou envio por navegador e servidor. Agrupe por chave de negócio e examine o tipo do evento, o identificador e as marcas de tempo. Preserve compras repetidas reais e lançamentos de reembolso. Corrija a emissão ou o consumo idempotente e meça novamente.
4. **Sobreposição entre canais.** Duas plataformas podem reivindicar a mesma compra legítima segundo suas janelas. Obtenha a união e a interseção dos conjuntos apenas se houver IDs comparáveis e autorizados. Totais agregados permitem diagnosticar discrepância, sem identificar exatamente quais pedidos se sobrepõem.
5. **Janelas e sensibilidade.** Recalcule dados elegíveis para a mesma janela, tipo de toque e modelo. Compare como mudam cobertura, total atribuído e ranking sob janelas plausíveis. Se o fornecedor só entregar agregados cuja janela não pode ser reproduzida, mantenha os números em linhas diferentes e descreva a incompatibilidade.

## Exemplo sintético

Foram realizados 100 pedidos líquidos. Um canal reivindicou 75 e outro 55 no mesmo universo. A razão de reivindicação é 130/100 = 1,30. Se cada canal contou cada pedido no máximo uma vez e ambos são subconjuntos desses 100, pelo menos 30 pedidos aparecem nos dois. Com IDs, se a união contiver 90 pedidos, a interseção será 75 + 55 − 90 = 40, e 10 ficarão fora da união. Sem confirmar esses pressupostos, informe apenas a razão. Se o denominador for zero, a razão fica indefinida.

Mantenha a diferença assinada entre reivindicado e realizado. Uma razão abaixo de um também pode coexistir com duplicações e lacunas. Defina tolerâncias segundo histórico, cobertura e impacto na decisão.

## Fechamento reproduzível

Registre versão da taxonomia de canais, parâmetros de campanha, classificação de tráfego desconhecido, data de extração e eventos de mudança. Proteja parâmetros contra dados pessoais. Distinga origem do primeiro usuário, da sessão e do evento. Agregue por estado de consentimento apenas quando permitido. Documente como atrasos e reembolsos reabrem períodos. Marque revisões do histórico para que variação metodológica não apareça como crescimento do negócio.
