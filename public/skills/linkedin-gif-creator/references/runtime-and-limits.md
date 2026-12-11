# Runtime, dependências e limites

Esta referência diz o que a skill precisa para funcionar em cada nível, quais limites usa e o que não foi confirmado.

## 1. Níveis de capacidade (tiers)

Antes de começar, descubra em qual nível você está. Não prometa um GIF pronto se o ambiente não consegue renderizar.

| Tier | O que existe | O que você entrega |
|---|---|---|
| **A: render completo** | Python 3.11+ (testado em 3.11), Pillow, Playwright com navegador (Chromium, Chrome ou Edge) | GIF final, roteiro, alt text, prévia 360 px, folha de contato, relatório |
| **B: lint sem render** | Python 3.11+ (só biblioteca padrão; testado em 3.11), sem navegador | Roteiro JSON validado pelo lint, storyboard, instruções para renderizar em outra máquina |
| **C: sem execução** | Nenhum script | Storyboard em texto seguindo `spec-schema.md`, checklist de QA feito à mão, instruções para montar no editor do usuário |

Como descobrir o tier:

```text
python --version
python scripts/render_gif.py --check
```

- Se `--check` retorna 0: tier A.
- Se `python` existe mas `--check` falha por Pillow ou navegador: tier B. Use `lint_spec.py`, que não precisa de nada além da biblioteca padrão.
- Se não há Python: tier C.

Nunca diga "o GIF foi gerado" no tier B ou C. Diga o que foi validado e o que falta renderizar.

## 2. Instalação (tier A)

```text
python -m pip install -r scripts/requirements.txt
python -m playwright install chromium
python scripts/render_gif.py --check
```

O `--check` tenta, nesta ordem: Chromium do Playwright, Chrome instalado, Edge instalado. Se um deles abrir, o render funciona.

## 3. Comandos

A partir da pasta da skill:

| Ação | Comando |
|---|---|
| Validar roteiro | `python scripts/lint_spec.py roteiro.json` |
| Validar roteiro com legenda | `python scripts/lint_spec.py roteiro.json --caption legenda.txt` |
| Renderizar | `python scripts/render_gif.py roteiro.json --out PASTA` |
| QA do GIF | `python scripts/qa_gif.py PASTA/roteiro.gif` |
| Autoteste (exemplos e fixtures) | `python scripts/selftest.py` |
| Autoteste só do lint | `python scripts/selftest.py --lint-only` |

Saídas do render: `<nome>.gif`, `report.json` (auditoria por cena), `alt-text.txt`. Saídas do QA: `qa/qa-report.json`, `qa/preview-360.png`, `qa/contact-sheet.png`.

Use uma pasta de saída fora da skill. Os scripts não gravam dentro da pasta da skill, exceto quando você aponta `--out` para lá.

## 4. Limites usados

| Limite | Valor usado | Base |
|---|---|---|
| Tamanho do GIF | 5 MB (teto conservador) | Documentação de anúncio do LinkedIn lista 5 MB para GIF em anúncio de imagem única. Guias de terceiros citam de 5 a 10 MB para posts orgânicos. Usamos o menor. |
| Quadros | 250 | Documentação de anúncio do LinkedIn lista 250 quadros para GIF. Uma página de ajuda de artigos cita 400, mas é para imagens de artigo, não post. |
| Dimensões | 1080x1350 e 1080x1080 | Guias de tamanho para posts de imagem em feed |
| Formatos | GIF final; entrada de imagem: PNG, JPG, SVG, WebP | Guias de plataforma |
| Legenda | 3.000 caracteres | Limite de referência para texto de post |
| Duração | 6 a 15 s recomendado; 30 s máximo | Convenção de pesquisa em feed; não é limite de plataforma |

Data de verificação dos limites de plataforma: dezembro de 2026. Sempre confirme no seu painel antes de publicar peça grande.

## 5. O que não foi confirmado

- **Autoplay e loop em posts orgânicos do LinkedIn**: não encontramos documentação oficial confirmando. Teste no seu dispositivo antes de depender disso.
- **Limite de tamanho exato para posts orgânicos**: as fontes divergem. Por isso o teto conservador de 5 MB.
- **Suporte de fonte no render**: a skill usa a fonte que estiver instalada no sistema. Se a fonte da marca não existir no ambiente, o resultado usa o fallback, e isso muda a largura do texto. Confira na prévia.

## 6. Problemas comuns

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| `navegador: falhou` no `--check` | Playwright sem navegador | `python -m playwright install chromium` |
| `pillow: AUSENTE` | dependência não instalada | `python -m pip install -r scripts/requirements.txt` |
| GIF acima de 5 MB | muitos quadros ou cenas longas | aumente `frame_ms` para 150 ou 200; reduza esperas; troque uma cena animada por `image` |
| Auditoria: fonte abaixo do mínimo | `type_scale` menor que o mínimo, ou texto de fonte calculada pequena | aumente o tamanho ou encurte o texto |
| Auditoria: transbordo | conteúdo maior que a área | reduza itens, espaçamentos ou texto; divida em duas cenas |
| Texto cortado ou com fonte estranha | fonte da marca não instalada | use fonte disponível ou um fallback conhecido |
| Caracteres quebrados no terminal (Windows) | console sem UTF-8 | rode com `PYTHONUTF8=1` ou use o Windows Terminal |
| `imagem não encontrada` | `src` relativo ao lugar errado | o caminho é relativo ao arquivo do roteiro |

## 7. Privacidade e segurança

- Os scripts não enviam dados para fora da máquina. O render usa um navegador local e arquivos temporários, que são apagados ao final.
- Não coloque tokens, senhas ou dados pessoais no roteiro. O roteiro vira texto dentro do HTML temporário.
- Logos, fotos e textos de terceiros: confira permissão antes de incluir.

## Codificação do GIF (v1.2.0)

- **Paleta global**: uma paleta de 255 cores para o GIF inteiro. Paleta por quadro multiplica o tamanho. O índice 255 fica livre para a transparência da codificação diferencial.
- **Codificação diferencial**: com `optimize=True` no Pillow, cada quadro grava só a área que mudou; pixels iguais ao quadro anterior viram transparentes. Em uma peça de referência de 120 quadros a 10 por segundo, com seis elementos em movimento e um vídeo em loop, o arquivo ficou em cerca de 1,8 MB (medição em um projeto, não garantia).
- **Limites adotados nesta skill**: 5 MB e 250 quadros únicos. Confirme os limites da plataforma antes de publicar; esta skill não os verifica no feed.

## Vídeo com transparência como elemento

- Extraia os quadros com ffmpeg, em RGBA. Para WebM VP9 com alfa, force o decodificador `libvpx-vp9` (`-c:v libvpx-vp9`); sem ele o alfa pode se perder e aparecer um retângulo de fundo.
- Desenhe o quadro sobre a arte com canvas. Não use moldura, caixa ou círculo para encaixar o vídeo; ele fica direto sobre o fundo.
- Teste o alfa: componha um quadro sobre uma cor sólida. Só o objeto deve aparecer, sem bordas do fundo original.
- Corte o vídeo para a duração do loop (`duration_ms`) antes de extrair, para não gastar quadros fora do ciclo.


O QA gera as prévias inicial e final em 360 px e folhas de contato paginadas com todos os frames em sequência. Confira no `qa-report.json` que as páginas cobrem o intervalo completo. A contagem de texto no `report.json` cobre texto DOM renderizado; conteúdo textual dentro de imagens incorporadas exige OCR e revisão visual.
