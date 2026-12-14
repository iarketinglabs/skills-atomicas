# Checklist de entrega

Use antes de liberar um gráfico, painel ou infográfico para revisão humana ou publicação. Marque cada item com "sim", "não" ou "não se aplica". Um "não" vira pendência, com responsável.

**Comandos de apoio** (rodar a partir da raiz da skill, com Python 3.9 ou superior):

- `python scripts/contrast_check.py FRENTE:FUNDO ... --uso texto|texto-grande|grafico`
- `python scripts/check_numeric_claims.py dados.csv texto.txt`

## 1. Forma

- [ ] Um gráfico foi escolhido porque a tarefa exige padrão, tendência, distribuição ou relação (não por estética).
- [ ] Se um número bastava, o número está escrito com referência, sem gráfico.
- [ ] Se a base não sustenta a visualização, a entrega foi recusada ou reduzida, com motivo registrado.

## 2. Integridade

- [ ] Barras partem de zero, ou a exceção está rotulada e justificada.
- [ ] Não há eixo y duplo, ou ele está separado e justificado.
- [ ] Grupos de tamanhos diferentes estão normalizados por taxa ou proporção.
- [ ] Não há 3D nem área ou volume para comparar valores precisos.
- [ ] Dados ausentes estão marcados (não interpolados em silêncio).
- [ ] Janela temporal, exclusões e mudanças de definição estão declaradas.

## 3. Incerteza

- [ ] n aparece sempre que há média, proporção ou taxa.
- [ ] O intervalo é nomeado (confiança, credibilidade, desvio, faixa de previsão).
- [ ] Há uma frase em linguagem simples explicando a incerteza, quando ela importa para a decisão.
- [ ] Média não é representada só por barra cheia.

## 4. Cor e acessibilidade

- [ ] Texto com contraste de pelo menos 4,5:1; elementos gráficos com pelo menos 3:1 (`scripts/contrast_check.py`).
- [ ] A paleta foi testada para deficiência de visão de cores.
- [ ] A cor tem redundância (rótulo, forma, padrão ou posição).
- [ ] Não há escala arco-íris.
- [ ] Há texto alternativo em duas partes (`assets/alt-text-e-tabela.template.md`).
- [ ] Há tabela acessível ou link para os dados agregados.
- [ ] Toda informação do hover também está disponível por teclado (se houver interação).

## 5. Narrativa

- [ ] O título enuncia uma conclusão verificável nos dados.
- [ ] O subtítulo traz métrica, unidade, período e recorte.
- [ ] Os rótulos são diretos; a legenda só existe quando inevitável.
- [ ] Há um destaque; o restante está em cinza.
- [ ] Cada afirmação do texto está nos dados ou marcada como hipótese.

## 6. Proveniência

- [ ] Nota de proveniência preenchida (`assets/nota-de-proveniencia.template.md`).
- [ ] Fonte, data de extração, período, n e exclusões aparecem no entregável ou na nota.
- [ ] Definições das métricas estão disponíveis, com versão.

## 7. IA (aplicar se a IA participou da produção)

- [ ] Nenhum gráfico factual foi gerado por modelo de geração de imagem por pixels.
- [ ] Os sete portões de `references/08-ia-na-producao-visual.md` foram executados.
- [ ] `scripts/check_numeric_claims.py` foi rodado contra a tabela de dados, e as pendências foram resolvidas.
- [ ] Causas e interpretações externas estão marcadas como hipóteses.
- [ ] Um revisor humano revisou a tabela antes da narrativa.

## 8. Ética (aplicar se há pessoas, grupos pequenos ou decisão sensível)

- [ ] Quem pode ser prejudicado pela agregação foi identificado.
- [ ] Subgrupos pequenos estão agregados ou suprimidos.
- [ ] Base legal ou consentimento foi verificado com o responsável pelos dados.
- [ ] A decisão de publicar tem responsável humano nomeado.

## 9. Limites declarados

- [ ] Informei o que não foi verificado (por exemplo, renderização em outros dispositivos, leitura com leitor de tela, comportamento em impressão).
- [ ] Informei o que depende de revisão humana.

## Registro

| Item pendente | Responsável | Prazo |
|---|---|---|
| | | |
