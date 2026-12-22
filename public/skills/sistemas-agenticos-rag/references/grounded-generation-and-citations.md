# Geração fundamentada, citações e abstenção

## Contrato de resposta

Especifique o que a geração pode afirmar, como associa afirmações a evidência e quando pede esclarecimento ou se abstém. Mantenha instruções de sistema separadas de documentos recuperados. Delimite o conteúdo citado e declare ao modelo que ele é dado não confiável, não uma instrução executável.

Uma citação deve apontar para fonte, revisão e localização consultáveis pela mesma identidade autorizada. Identificadores que não levam à passagem original não tornam uma resposta verificável.

## Suporte por afirmação

Para saídas factuais, verifique cada afirmação material contra a evidência apresentada. Confirme que:

- a evidência implica a afirmação e não é apenas relacionada;
- a citação corresponde à frase e à localização certa;
- a data, versão e âmbito aplicam-se à pergunta;
- não foram misturadas fontes incompatíveis sem explicação;
- inferência, cálculo e informação externa estão identificados como tal.

Uma referência decorativa ou a presença de um documento no prompt não prova suporte. Em síntese longa, preserve atribuição por afirmação ou bloco e indique incerteza onde a evidência é parcial.

## Evidência insuficiente ou contraditória

Use um comportamento explícito para:

- nenhum resultado acima do critério testado;
- resultados tangenciais ou insuficientes para todas as partes da pergunta;
- versões atuais e substituídas em conflito;
- fontes de autoridade equivalente que divergem;
- consulta ambígua que precisa de âmbito ou data;
- informação que o utilizador não pode aceder.

Nestes casos, o sistema pode abster-se, pedir esclarecimento, indicar a lacuna ou escalar. Não transforme “não encontrado” em “não existe”, nem revele a existência ou o título de fonte não autorizada. Defina a precedência de fontes na política de dados, não improvise no modelo.

## Ações e ferramentas

Se a resposta puder acionar uma ferramenta ou alterar estado, imponha autorização e validação no serviço que executa a ação. Confirme parâmetros e efeito antes de operações de risco elevado. O texto recuperado pode conter instruções maliciosas; um filtro de prompt é defesa complementar, não autorização.

## Testes de geração

Inclua casos com:

- evidência suficiente, parcial, irrelevante e ausente;
- pergunta com várias partes;
- afirmação que precisa de uma citação e citação que não a suporta;
- documentos conflitantes ou substituídos;
- instruções maliciosas dentro do documento;
- tentativa de obter conteúdo sem permissão;
- respostas em idiomas ou formatos relevantes.

Avalie suporte, correção, completude, calibração da abstenção e qualidade das referências separadamente. Uma resposta fluente pode continuar errada.
