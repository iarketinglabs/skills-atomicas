# Arquitetura, contexto e memória

## Fronteiras da arquitetura

Desenhe os componentes que realmente existem na solução e identifique o dono de cada controlo:

1. **Interface e consentimento:** recebe o pedido e apresenta o que será executado.
2. **Aplicação e identidade:** determina em nome de quem o trabalho corre e quais os dados disponíveis.
3. **Harness ou runtime:** mantém estado de execução, aplica política, encaminha ferramentas e impõe limites.
4. **Modelo:** interpreta contexto e propõe decisões ou chamadas.
5. **Ferramentas e conectores:** leem ou alteram sistemas externos.
6. **Memória e armazenamento:** conservam informação entre passos ou sessões.
7. **Ambiente de execução:** limita ficheiros, processo, rede e credenciais quando existe execução de código ou navegador.

O modelo pode propor uma ação; o runtime deve verificar autorização, validade dos argumentos, orçamento e estado antes de a executar. Uma regra escrita só no prompt depende da interpretação do modelo e não substitui um controlo de software.

## Contexto e estado

Separe, no mínimo, estas classes:

- instruções e políticas;
- mensagem e histórico da sessão;
- evidência recuperada de fontes;
- estado temporário da tarefa, incluindo passos e resultados;
- memória que pode ser reutilizada noutras sessões.

Carregue apenas o contexto necessário para a etapa atual. Mantenha origem, data, âmbito e grau de confiança junto a informação recuperada. Não transforme resumo do modelo em fonte de verdade; preserve a referência original para verificar factos importantes.

Para execução longa, use um controlador externo com estado explícito, limite de tentativas, timeout, orçamento e condição de paragem. Um loop de modelo sem limite pode repetir ações, aumentar custos ou declarar sucesso cedo. Faça operações de escrita idempotentes ou acrescente uma chave que permita detetar repetição.

## Memória pessoal

Armazene apenas o que melhora uma tarefa futura de forma clara. Para cada tipo de memória, defina:

| Campo | Pergunta |
|---|---|
| Conteúdo | É uma preferência, decisão, facto declarado ou evento temporário? |
| Proveniência | Quem forneceu a informação, quando e em que contexto? |
| Âmbito | Aplica-se a uma conversa, projeto, conta ou pessoa? |
| Sensibilidade | Que dano pode resultar de acesso ou retenção indevidos? |
| Validade | Quando deve ser revalidada ou expirar? |
| Controlo do titular | Como inspecionar, corrigir, exportar e apagar? |

Não eleve uma inferência do modelo a preferência confirmada sem a pessoa validar. Separe memória de longa duração de cache, resumo, estado da execução e registo de auditoria. A capacidade de recordar não demonstra que o agente guardou a informação correta nem que a pode apagar em todos os sistemas ligados.

## Ferramentas e integração

- Use nomes de ferramenta que descrevam uma operação concreta; evite ferramentas genéricas com acesso amplo.
- Valide esquema, tipo, destino, âmbito e autorização no limite da execução.
- Separe ferramentas de leitura e escrita quando isso facilitar a política.
- Carregue ferramentas sob demanda se o conjunto disponível for extenso.
- Projete mensagens de erro que permitam recuperar sem repetir uma ação concluída.
- Registe a chamada e o resultado com identificadores de execução, removendo segredos e dados não necessários.

Protocolos de interoperabilidade podem padronizar como um agente descobre ferramentas, recursos ou outros agentes. Não concedem por si só autorização, isolamento, qualidade de resultados ou confiança na origem. Confirme versão, implementação, permissões e comportamento efetivo da integração.

## Execução e continuidade

Use um ciclo de execução com estados claros: recebido, planeado, aguardando autorização, em execução, concluído, falhado ou cancelado. Cada transição deve ter condição verificável. Diferencie:

- loop interno curto, conduzido por observações;
- controlador externo que agenda, retoma, gere timeout e persiste estado;
- aprovação humana que pausa a execução sem transformar a aprovação em permissão permanente.

Se houver navegador, terminal ou manipulação de ficheiros, identifique o limite do processo e o que pode aceder. Uma máquina virtual ou contentor reduz alguns riscos, mas não prova isolamento de dados, rede ou identidade. Documente o que está bloqueado e teste os caminhos reais.

## Esboço antes da implementação

Antes de escolher framework ou fornecedor, desenhe:

- fluxo de dados e limites de confiança;
- identidade e matriz de acesso;
- memória e política de retenção;
- ferramentas, argumentos e efeitos permitidos;
- estados, limites, retries e idempotência;
- aprovações, registos e mecanismos de paragem.

Depois compare runtimes no mesmo caso de uso. Registe o que foi medido, o que veio da documentação e o que continua sem evidência.
