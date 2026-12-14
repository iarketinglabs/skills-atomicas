#!/usr/bin/env python3
"""Confere o contraste WCAG 2.2 entre pares de cores.

Uso:
  python scripts/contrast_check.py 1F4E79:FFFFFF 767676:FFFFFF --uso texto

Cada par é FRENTE:FUNDO em hexadecimal, com ou sem "#", com 3 ou 6 dígitos.

Usos e mínimos:
  texto        texto normal, 4,5:1 (critério 1.4.3)
  texto-grande texto de 18 pt ou 14 pt em negrito, 3:1 (critério 1.4.3)
  grafico      elementos gráficos necessários ao entendimento e indicadores de foco, 3:1 (critérios 1.4.11 e 2.4.7)

Código de saída: 0 se todos os pares passam; 1 se algum falha ou é inválido.
Somente biblioteca padrão.
"""
import argparse
import sys

MINIMOS = {"texto": 4.5, "texto-grande": 3.0, "grafico": 3.0}


def parse_hex(valor):
    """Converte '#1F4E79', '1F4E79' ou '1F4' em tupla (R, G, B) de 0 a 255."""
    v = valor.strip().lstrip("#")
    if len(v) == 3:
        v = "".join(c * 2 for c in v)
    if len(v) != 6 or any(c not in "0123456789abcdefABCDEF" for c in v):
        raise ValueError(f"cor inválida: {valor!r}")
    return tuple(int(v[i:i + 2], 16) for i in (0, 2, 4))


def _canal_linear(c8):
    c = c8 / 255
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def luminancia_relativa(rgb):
    r, g, b = (_canal_linear(x) for x in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def razao_contraste(cor_a, cor_b):
    la, lb = luminancia_relativa(cor_a), luminancia_relativa(cor_b)
    claro, escuro = max(la, lb), min(la, lb)
    return (claro + 0.05) / (escuro + 0.05)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Confere contraste WCAG 2.2 entre pares de cores.")
    parser.add_argument("pares", nargs="+", help="pares FRENTE:FUNDO em hexadecimal")
    parser.add_argument("--uso", choices=sorted(MINIMOS), default="texto", help="tipo de elemento (padrão: texto)")
    args = parser.parse_args(argv)

    minimo = MINIMOS[args.uso]
    falhas = 0
    for par in args.pares:
        try:
            frente, fundo = par.split(":")
            razao = razao_contraste(parse_hex(frente), parse_hex(fundo))
        except ValueError as erro:
            print(f"ERRO   {par}: {erro}")
            falhas += 1
            continue
        ok = razao >= minimo
        falhas += 0 if ok else 1
        estado = "OK    " if ok else "FALHA "
        print(f"{estado}{frente} sobre {fundo}: {razao:.3f}:1 (mínimo {minimo}:1, uso {args.uso})")
    return 1 if falhas else 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except AttributeError:
        pass
    sys.exit(main())
