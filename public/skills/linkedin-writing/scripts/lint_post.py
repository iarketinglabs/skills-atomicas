#!/usr/bin/env python3
"""Métricas e sinais de um rascunho de post para LinkedIn.

Uso:
  python lint_post.py caminho/rascunho.md
  python lint_post.py caminho/rascunho.md --format json
  python lint_post.py - < rascunho.md
  python lint_post.py --self-test

Consultivo: devolve métricas e alertas para a revisão humana. Não reescreve,
não bloqueia e não imprime o texto do post. Requer apenas Python 3 (stdlib).

Limites: 3.000 caracteres é o limite documentado pelo LinkedIn. As dobras de
140 (celular) e 210 (desktop) caracteres são estimativas de terceiros, não
oficiais. Os sinais de tom são heurísticas, não prova de autoria.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

LIMITE_DOCUMENTADO = 3000
DOBRA_CELULAR = 140
DOBRA_DESKTOP = 210
PARAGRAFO_LONGO = 350
ESTRUTURA_MINIMA = 3  # listas ou subtítulos para textos longos

PROMESSA = re.compile(
    r"\b(viraliz\w*|alcance garantido|bomb(?:ar|a|ou)\b|"
    r"garant\w+ (?:alcance|engajamento|curtidas)|algoritmo (?:vai|favorece|prioriza))",
    re.IGNORECASE,
)
ESCASSEZ = re.compile(
    r"(últimas? vagas|só hoje|so hoje|última chance|ultima chance|corre que|"
    r"acaba (?:hoje|amanh[ãa]))",
    re.IGNORECASE,
)
ISCA = re.compile(
    r"(marque (?:um |uma )?(?:amig\w+|colega|algu[ée]m)|"
    r"comente (?:sim|eu quero)\b|compartilhe se\b)",
    re.IGNORECASE,
)
ABERTURA_GENERICA = re.compile(
    r"^\s*(hoje (?:vou|quero)|neste post|nesse post|neste texto|vamos falar|"
    r"voc[eê] sabia|ol[aá][,!]?\s)",
    re.IGNORECASE,
)
CLICHE = re.compile(
    r"(no mundo de hoje|no cen[aá]rio atual|[ée] importante ressaltar|"
    r"vale ressaltar|vamos mergulhar|mergulh\w+ (?:no|nesse|neste)|"
    r"desbloque\w+|[ée] crucial|neste sentido|nesse sentido)",
    re.IGNORECASE,
)
CTA_TIPOS = {
    "comentario": r"\b(comente\w*|respond\w+|deixe (?:um |seu |sua )?coment\w+)",
    "salvar": r"\b(salv\w+|guard\w+)\b",
    "compartilhar": r"\b(compartilh\w+|repost\w*|mande (?:para|pro)\b)",
    "seguir": r"\b(sigam?|seguir)\b",
    "clique": r"\b(clique\w*|acesse\w*|baixe\w*|inscreva\w*|link\b)",
    "mensagem": r"(\bme (?:chame|envie|mande)\b|\bmensagem\b|\bDM\b|\binbox\b|\bdirect\b)",
}
LISTA = re.compile(r"^\s*(?:[-*•▪]|\d+[.)]|[✓✔✅❌→↓➜➡])\s+", re.MULTILINE)
SETAS = re.compile(r"[→↓⇒➜➡]")
URLS = re.compile(r"https?://\S+|\bwww\.\S+", re.IGNORECASE)
HASHTAGS = re.compile(r"(?<![\w&])#\w+")
EMOJIS = re.compile("[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF]")
NUMERO = re.compile(r"\d")
FIM_DE_FRASE = re.compile(r"[.!?…]+(?:\s+|$)")


def normalizar(texto: str) -> str:
    return texto.replace("\r\n", "\n").replace("\r", "\n").strip()


def paragrafos(texto: str) -> list[str]:
    return [p for p in re.split(r"\n\s*\n", texto) if p.strip()]


def primeira_linha(texto: str) -> str:
    for linha in texto.splitlines():
        if linha.strip():
            return linha.strip()
    return ""


def ultima_linha(texto: str) -> str:
    for linha in reversed(texto.splitlines()):
        if linha.strip():
            return linha.strip()
    return ""


def primeira_frase(texto: str) -> str:
    m = FIM_DE_FRASE.search(texto)
    return texto[: m.end()].strip() if m else texto.strip()


def analisar(texto: str) -> dict:
    t = normalizar(texto)
    chars = len(t)
    palavras = len(t.split())
    pars = paragrafos(t)
    frases = [f for f in FIM_DE_FRASE.split(t) if f and f.strip()]
    pf = primeira_frase(t)
    fl = primeira_linha(t)
    ult = ultima_linha(t)
    listas = len(LISTA.findall(t))
    tipos_cta = [nome for nome, padrao in CTA_TIPOS.items()
                 if re.search(padrao, t[-400:], re.IGNORECASE)]
    longos = [p for p in pars if len(p) > PARAGRAFO_LONGO]
    emojis = len(EMOJIS.findall(t))
    exclamacoes = t.count("!")

    metricas = {
        "caracteres": chars,
        "palavras": palavras,
        "paragrafos": len(pars),
        "frases_aprox": len(frases),
        "palavras_por_frase_aprox": round(palavras / max(len(frases), 1), 1),
        "listas": listas,
        "setas": len(SETAS.findall(t)),
        "urls": len(URLS.findall(t)),
        "hashtags": len(HASHTAGS.findall(t)),
        "emojis": emojis,
        "exclamacoes": exclamacoes,
        "perguntas": t.count("?"),
        "termina_em_pergunta": ult.endswith("?"),
        "primeira_frase_caracteres": len(pf),
        "primeira_frase_dentro_da_dobra_celular": len(pf) <= DOBRA_CELULAR,
        "primeira_frase_dentro_da_dobra_desktop": len(pf) <= DOBRA_DESKTOP,
        "numero_nos_200_primeiros": bool(NUMERO.search(t[:200])),
        "paragrafos_longos": len(longos),
        "tipos_cta_final": tipos_cta,
    }

    alertas = []
    if chars > LIMITE_DOCUMENTADO:
        alertas.append(f"acima do limite documentado de {LIMITE_DOCUMENTADO} caracteres")
    if len(pf) > DOBRA_CELULAR:
        alertas.append("primeira frase com mais de 140 caracteres: a promessa pode ficar "
                       "depois da dobra no celular (estimativa)")
    if ABERTURA_GENERICA.search(fl):
        alertas.append("primeira linha com abertura genérica: teste os mecanismos de hook")
    if not metricas["numero_nos_200_primeiros"]:
        alertas.append("sem número nos primeiros 200 caracteres: confira se a tese tem "
                       "especificidade suficiente")
    if chars > 800 and len(pars) < 3:
        alertas.append("texto acima de 800 caracteres com poucas quebras de parágrafo")
    if longos:
        alertas.append(f"{len(longos)} parágrafo(s) com mais de {PARAGRAFO_LONGO} caracteres: "
                       "quebre por função")
    if chars > 2000 and listas + len(re.findall(r"^#{1,4} |^[A-ZÀ-Ú][^\n]{2,40}:$", t, re.M)) < ESTRUTURA_MINIMA:
        alertas.append("acima de 2.000 caracteres sem estrutura visível (listas ou subtítulos)")
    if not tipos_cta:
        alertas.append("nenhuma CTA nas últimas 400 caracteres: confirme se é intencional")
    if len(tipos_cta) >= 3:
        alertas.append(f"{len(tipos_cta)} tipos de CTA no fecho ({', '.join(tipos_cta)}): "
                       "mantenha um")
    if PROMESSA.search(t):
        alertas.append("promessa de alcance ou viralização: remova")
    if ESCASSEZ.search(t):
        alertas.append("linguagem de escassez: confirme que a condição existe ou remova")
    if ISCA.search(t):
        alertas.append("isca de engajamento: troque por pergunta específica ou recompensa nomeada")
    if CLICHE.search(t):
        alertas.append("clichê de texto genérico: substitua por conteúdo específico")
    if metricas["hashtags"] > 3:
        alertas.append("mais de três hashtags")
    if exclamacoes > 1:
        alertas.append("mais de uma exclamação")
    if emojis > max(2, len(pars) // 2):
        alertas.append("muitos emojis para o número de blocos: use só com função")
    if not fl:
        alertas.append("texto vazio")

    return {"metricas": metricas, "alertas": alertas}


def formatar_texto(res: dict) -> str:
    linhas = [f"{k}: {v}" for k, v in res["metricas"].items()]
    if res["alertas"]:
        linhas.append("alertas:")
        linhas += [f"  - {a}" for a in res["alertas"]]
    else:
        linhas.append("alertas: nenhum")
    return "\n".join(linhas)


def ler(caminho: str) -> str:
    if caminho == "-":
        return sys.stdin.read()
    return Path(caminho).read_text(encoding="utf-8")


def self_test() -> int:
    exemplo = (
        "Sua reunião de terça terminou sem decisão.\n\n"
        "O motivo costuma ser o mesmo: ninguém é dono do próximo passo.\n\n"
        "Três ajustes que testei:\n"
        "1. Nomeie um responsável por ação.\n"
        "2. Defina o critério de conclusão.\n"
        "3. Revise pendências em 48 horas.\n\n"
        "Comente qual destes ajustes você testaria primeiro."
    )
    m = analisar(exemplo)["metricas"]
    assert m["listas"] == 3, m
    assert m["primeira_frase_dentro_da_dobra_celular"] is True, m
    assert m["tipos_cta_final"] == ["comentario"], m
    assert m["numero_nos_200_primeiros"] is True, m  # a lista numerada aparece nos primeiros 200 caracteres
    assert any("promessa" in a for a in analisar("Este método vai viralizar.")["alertas"])
    assert any("escassez" in a for a in analisar("Últimas vagas hoje!")["alertas"])
    assert any("isca" in a for a in analisar("Marque um amigo que precisa ver isso.")["alertas"])
    assert analisar("")["alertas"], "texto vazio deve gerar alerta"
    fixtures = sorted((Path(__file__).resolve().parent.parent / "evals" / "fixtures").glob("*.md"))
    assert len(fixtures) >= 3, f"esperados 3 fixtures, encontrados {len(fixtures)}"
    for f in fixtures:
        analisar(f.read_text(encoding="utf-8"))
    print(f"self-test ok ({len(fixtures)} fixtures)")
    return 0


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # consoles do Windows usam cp1252 por padrão
    parser = argparse.ArgumentParser(description="Métricas e sinais de um rascunho de post para LinkedIn.")
    parser.add_argument("arquivo", nargs="?", help="arquivo de texto, ou '-' para stdin")
    parser.add_argument("--format", choices=["text", "json"], default="text")
    parser.add_argument("--self-test", action="store_true", help="roda verificações internas")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test()
    if not args.arquivo:
        parser.error("informe um arquivo, '-' para stdin, ou use --self-test")
    res = analisar(ler(args.arquivo))
    if args.format == "json":
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print(formatar_texto(res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
