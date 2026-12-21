# Conformidade e entregabilidade

Esta referência estrutura verificações; não é parecer jurídico, diagnóstico técnico nem autorização de envio. Regras dependem da jurisdição, do destinatário, do conteúdo, do tipo de mensagem, do volume e do fornecedor. Uma base legal para tratar dados pessoais não determina, por si só, se o canal permite a mensagem.

## Portão de elegibilidade

Antes de considerar um envio real, confirme com os responsáveis adequados:

- país de origem e de destino e entidades que determinam os fins do tratamento;
- se o endereço identifica uma pessoa singular, um assinante coletivo ou outro destinatário;
- finalidade e natureza da mensagem, origem do contacto, data e expectativas razoáveis;
- base e transparência aplicáveis ao tratamento dos dados pessoais;
- regra específica de comunicações eletrónicas e requisitos nacionais;
- objeções, recusas, supressão, prazo de retenção e mecanismo de saída;
- termos da plataforma, política do provedor de envio e regras do setor;
- responsável interno pela aprovação e registo da decisão.

Não conclua que «B2B», «público na internet», «endereço genérico» ou «interesse legítimo» resolve todas as questões. País, tipo de destinatário ou origem desconhecidos deixam o envio bloqueado até à revisão competente. Preserve só os dados mínimos necessários para impedir novo contacto após uma oposição, conforme a política aprovada.

## Verificação atual

Quando uma campanha depende da regra atual, pesquise o texto oficial e a autoridade competente para cada jurisdição. Verifique a data, alterações, implementação nacional e categoria de destinatário; registe a fonte e a conclusão do responsável. Não use uma página de fornecedor de software como substituto da lei, nem um resumo de IA como fonte primária.

Pontos de partida oficiais consultados em 21-12-2026; volte a confirmar antes de utilizar:

- [Diretrizes de remetentes do Gmail](https://support.google.com/mail/answer/81126)
- [Práticas e requisitos do Yahoo Sender Hub](https://senders.yahooinc.com/best-practices/)
- [Microsoft: erro NDR 550 5.7.515 no Outlook.com](https://support.microsoft.com/en-us/outlook/fix-ndr-error-550-5-7-515-in-outlook-com)
- [FTC: guia de conformidade CAN-SPAM](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)
- [Diretiva ePrivacy 2002/58/CE, EUR-Lex](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02002L0058-20091219)
- [EDPB: orientações sobre interesse legítimo](https://www.edpb.europa.eu/system/files/2026-11/edpb_guidelines_202401_legitimateinterest_v2_en.pdf)
- [LGPD, texto compilado, Planalto](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm)
- [ANPD: guia orientativo sobre legítimo interesse](https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia_orientativo_hipoteses_legais_tratamento_de_dados_pessoais_legitimo_interesse)
- [Portugal: legislação consolidada no Diário da República](https://diariodarepublica.pt/); localize a versão e os artigos atuais aplicáveis e consulte a autoridade nacional quando necessário.

Esta lista é uma porta de entrada, não uma cobertura completa de países nem uma conclusão de aplicabilidade.

## Portão técnico

Com apoio de quem administra o domínio e o serviço de envio, verifique no contexto real:

- autenticação e alinhamento do domínio remetente (SPF, DKIM e DMARC, conforme aplicável);
- DNS, TLS e respostas de rejeição/deferimento pertinentes;
- reputação, reclamações, bounces e sinais reportados pelo provedor;
- lista válida, controlo de supressão e processo de descadastro/objeção;
- limites e requisitos atuais de cada provedor de destino e da ferramenta usada.

Autenticação não prova autorização legal, consentimento, entrega na caixa de entrada ou interesse. Não trate testes artificiais de interação, caixas descartáveis, domínios parecidos ou rotação de infraestrutura como forma de ultrapassar políticas ou reputação.

## Paragem e recuperação

Interrompa ou suspenda o lote afetado perante oposição não aplicada, lista de origem não explicada, alegação técnica sem prova, padrão de rejeições, reclamação acima do limite interno ou da política, falha de autenticação ou dúvida legal material. Preserve a evidência relevante, peça diagnóstico ao responsável competente e só retome depois de corrigir a causa e revalidar elegibilidade. Não aumente volume para «compensar» uma falha.
