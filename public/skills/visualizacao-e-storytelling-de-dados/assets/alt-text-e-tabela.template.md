# Texto alternativo e tabela acessível

Modelo para descrever um gráfico a quem não o vê. Substitua os colchetes pelo conteúdo verificado. Não preencha com valores que não estejam nos dados.

## Alt curto (uma frase)

[Tipo de gráfico] de [métrica] por [dimensão], [período]. [Conclusão principal, verificável nos dados.]

## Descrição estruturada

- **L1, codificação e estrutura:** tipo de gráfico, eixos, unidades, escalas, categorias e ordem.
- **L2, estatísticas:** valores extremos, referências (meta, média, período anterior) e intervalos quando existirem.
- **L3, padrões:** tendências, agrupamentos e exceções, descritos com os valores.

## Contexto externo (L4), opcional

Interpretação ou contexto que não está nos dados. Mantenha separado e marque assim:

> Interpretação, não verificada nos dados: [texto].

Se não houver contexto verificado, omita esta seção.

## Tabela acessível

| [Dimensão] | [Métrica] | [Unidade] | [Período] |
|---|---|---|---|
| [valor] | [valor] | [unidade] | [período] |

**Legenda da tabela:** fonte, data de extração, n e exclusões. Link para a nota de proveniência, se houver.

## Verificação antes de publicar

- [ ] O alt curto cabe em uma frase e diz a conclusão.
- [ ] L1 a L3 descrevem o gráfico sem interpretação.
- [ ] L4 está separado e marcado.
- [ ] Todo número do texto aparece na tabela (`scripts/check_numeric_claims.py`).
- [ ] A tabela tem cabeçalhos e unidades.
