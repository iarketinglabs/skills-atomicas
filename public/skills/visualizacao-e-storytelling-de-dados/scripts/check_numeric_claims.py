#!/usr/bin/env python3
"""Confere se os números de um texto existem na tabela de dados.

Uso:
  python scripts/check_numeric_claims.py dados.csv texto.txt [--incluir-anos]

dados.csv: tabela com cabeçalho na primeira linha. Separador "," ou ";" (detectado).
texto.txt: título, anotações, legenda ou narrativa, em texto simples.

Regras:
- Vírgula sem ponto é decimal (pt-BR). Ponto seguido de exatamente três dígitos, sem outra
  casa decimal, é separador de milhar (1.234). Se os dois aparecem, o último é o decimal.
- Número com "%" é aceito se o valor da tabela ou o mesmo valor multiplicado por 100 coincidir.
- A tolerância é meia unidade da última casa decimal escrita no texto.
- Datas (2026-12-14, 14/12/2026) e anos de 1900 a 2100 são ignorados. Use --incluir-anos para contá-los.
- Variações, somas e médias não estão na tabela. Elas aparecem como pendências: confirme o cálculo
  e registre-o na nota de proveniência.

Código de saída: 0 sem pendências; 1 com pendências; 2 erro de entrada.
Somente biblioteca padrão.
"""
import argparse
import csv
import re
import sys
from pathlib import Path

NUM_RE = re.compile(r"(?<![\w.,])-?\d+(?:[.,]\d+)*%?(?!\w)")
NUMERO_CELULA_RE = re.compile(r"-?\d+(?:[.,]\d+)*%?")
DATA_RE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b|\b\d{1,2}/\d{1,2}/\d{2,4}\b")


def parse_number(token):
    """Converte '1.234,5', '1,234.5', '12,5%', '-3,2' ou '1.234' em (valor, percentual, casas decimais)."""
    s = token.strip()
    pct = s.endswith("%")
    s = s.rstrip("%")
    neg = s.startswith("-")
    s = s.lstrip("-")
    if "," in s and "." in s:
        if s.rfind(",") > s.rfind("."):
            s = s.replace(".", "").replace(",", ".")
        else:
            s = s.replace(",", "")
    elif "," in s:
        s = s.replace(",", ".")
    elif re.fullmatch(r"\d{1,3}(?:\.\d{3})+", s):
        s = s.replace(".", "")
    valor = float(s)
    casas = len(s.split(".", 1)[1]) if "." in s else 0
    return (-valor if neg else valor), pct, casas


def carregar_valores_tabela(texto_csv):
    """Lê todas as células numéricas da tabela, exceto o cabeçalho."""
    primeira = texto_csv.splitlines()[0] if texto_csv.strip() else ""
    separador = ";" if primeira.count(";") > primeira.count(",") else ","
    linhas = list(csv.reader(texto_csv.splitlines(), delimiter=separador))
    valores = []
    for linha in linhas[1:]:
        for celula in linha:
            c = celula.strip()
            if NUMERO_CELULA_RE.fullmatch(c):
                valores.append(parse_number(c)[0])
    return valores


def extrair_afirmacoes(texto, incluir_anos=False):
    """Retorna (linha, token, valor, percentual, casas, contexto) para cada número do texto."""
    afirmacoes = []
    for numero_linha, linha in enumerate(texto.splitlines(), start=1):
        limpa = DATA_RE.sub(" ", linha)
        for m in NUM_RE.finditer(limpa):
            token = m.group(0)
            valor, pct, casas = parse_number(token)
            eh_ano = re.fullmatch(r"\d{4}", token) and 1900 <= valor <= 2100
            if eh_ano and not pct and not incluir_anos:
                continue
            afirmacoes.append((numero_linha, token, valor, pct, casas, linha.strip()))
    return afirmacoes


def encontrado_na_tabela(valor, pct, casas, valores_tabela):
    tolerancia = 0.5 * 10 ** (-casas) if casas else 0.5
    for t in valores_tabela:
        candidatos = (t, t * 100) if pct else (t,)
        if any(abs(c - valor) <= tolerancia + 1e-9 for c in candidatos):
            return True
    return False


def main(argv=None):
    parser = argparse.ArgumentParser(description="Confere se os números do texto existem na tabela.")
    parser.add_argument("tabela", help="arquivo CSV com cabeçalho")
    parser.add_argument("texto", help="arquivo de texto com as afirmações numéricas")
    parser.add_argument("--incluir-anos", action="store_true", help="também conta anos de 1900 a 2100")
    args = parser.parse_args(argv)

    try:
        texto_tabela = Path(args.tabela).read_text(encoding="utf-8-sig")
        texto = Path(args.texto).read_text(encoding="utf-8-sig")
    except OSError as erro:
        print(f"Erro de leitura: {erro}", file=sys.stderr)
        return 2

    valores = carregar_valores_tabela(texto_tabela)
    if not valores:
        print("A tabela não tem valores numéricos após o cabeçalho.", file=sys.stderr)
        return 2

    afirmacoes = extrair_afirmacoes(texto, incluir_anos=args.incluir_anos)
    pendencias = [a for a in afirmacoes if not encontrado_na_tabela(a[2], a[3], a[4], valores)]

    for numero_linha, token, _, _, _, contexto in pendencias:
        print(f"linha {numero_linha}: '{token}' não encontrado na tabela (verificar cálculo ou fonte) | {contexto[:120]}")
    print(f"{len(afirmacoes)} número(s) verificado(s); {len(pendencias)} pendência(s).")
    return 1 if pendencias else 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except AttributeError:
        pass
    sys.exit(main())
