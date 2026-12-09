#!/usr/bin/env python3
"""Lint determinístico de um roteiro JSON, antes de qualquer render.

Uso:
    python lint_spec.py roteiro.json [--caption legenda.txt]

Saída: uma linha por achado, com nível (erro/aviso) e código.
Código de saída: 0 sem erros; 1 com erros; 2 roteiro ilegível.
"""
from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from gifkit import (  # noqa: E402
    CAPTION_MAX_CHARS, CTA_KINDS, DURATION_HARD_MAX_MS, DURATION_MAX_MS, DURATION_MIN_MS,
    END_HOLD_MS_MIN, FRAME_MS_RANGE, ICONS_DIR, ALLOWED_SIZES, MAX_FRAMES, MIN_SIZE,
    ROLE_WORD_BUDGET, SCENE_TYPES, SpecError, items_of, meta_of, normalize_text,
    resolve_brand, scene_strings, theme_contrast_failures, word_count,
)
from scenes import plan  # noqa: E402


@dataclass
class Finding:
    level: str  # "erro" ou "aviso"
    code: str
    message: str


REQUIRED = {
    "cover": ("title",),
    "steps": ("title", "items"),
    "cards": ("title", "items"),
    "compare": ("left", "right"),
    "stat": ("value", "label"),
    "statement": ("text",),
    "image": ("src",),
}


def lint(spec, spec_dir: Path, caption: str | None = None) -> list[Finding]:
    found: list[Finding] = []

    def err(code: str, msg: str) -> None:
        found.append(Finding("erro", code, msg))

    def warn(code: str, msg: str) -> None:
        found.append(Finding("aviso", code, msg))

    if not isinstance(spec, dict):
        err("E_SCHEMA", "a raiz do roteiro deve ser um objeto JSON")
        return found

    meta = meta_of(spec)
    if meta["role"] not in ROLE_WORD_BUDGET:
        err("E_SCHEMA", f"meta.role inválido: {meta['role']} (use {', '.join(ROLE_WORD_BUDGET)})")
    if tuple(meta["size"]) not in ALLOWED_SIZES:
        warn("W_SIZE", f"tamanho {meta['size']} fora do padrão 1080x1350 (4:5) ou 1080x1080 (1:1)")
    lo, hi = FRAME_MS_RANGE
    if not lo <= int(meta["frame_ms"]) <= hi:
        err("E_FRAME_MS", f"meta.frame_ms deve estar entre {lo} e {hi}")
    for key, value in meta["type_scale"].items():
        floor = MIN_SIZE.get(key)
        if floor and int(value) < floor:
            err("E_FONT_MIN", f"type_scale.{key} = {value}px abaixo do mínimo de {floor}px para 1080 px de largura")

    try:
        brand = resolve_brand(spec)
    except SpecError as exc:
        err("E_THEME", str(exc))
        brand = None
    if brand:
        for fg, bg, ratio, need in theme_contrast_failures(brand["tokens"]):
            err("E_CONTRAST", f"contraste {fg} sobre {bg} = {ratio}:1, mínimo {need}:1")
        if not brand["handle"]:
            warn("W_HANDLE", "brand.handle vazio: sem assinatura no rodapé")

    cta = spec.get("cta")
    if cta is None:
        err("E_CTA", "cta é obrigatório (use kind: none se não houver chamada para ação)")
        cta = {"kind": "none"}
    kind = cta.get("kind", "none")
    if kind not in CTA_KINDS:
        err("E_CTA", f"cta.kind inválido: {kind} (use {', '.join(CTA_KINDS)})")
    if kind == "keyword":
        keyword = str(cta.get("keyword", "")).strip()
        if not re.fullmatch(r"[A-Za-zÀ-ú]{2,14}", keyword):
            err("E_CTA_KEYWORD", "cta.keyword deve ter 2 a 14 letras, sem espaços (ex.: GUIA)")
    label = str(cta.get("label", ""))
    if label and word_count(label) > 6:
        warn("W_CTA_LABEL", "cta.label tem mais de 6 palavras; a barra de CTA fica pesada")

    scenes = spec.get("scenes")
    if not isinstance(scenes, list) or not scenes:
        err("E_SCHEMA", "scenes deve ser uma lista com ao menos uma cena")
        return found
    if len(scenes) > 12:
        err("E_SCENES", f"{len(scenes)} cenas; o limite é 12")
    elif len(scenes) > 7:
        warn("W_SCENES", f"{len(scenes)} cenas: a sequência pode aumentar o esforço de leitura; mantenha só as cenas necessárias")

    budget = ROLE_WORD_BUDGET.get(meta["role"], 90)
    for index, scene in enumerate(scenes):
        where = f"cena {index + 1}"
        if not isinstance(scene, dict):
            err("E_SCHEMA", f"{where}: deve ser objeto")
            continue
        kind_s = scene.get("type")
        if kind_s not in SCENE_TYPES:
            err("E_SCENE_TYPE", f"{where}: tipo inválido '{kind_s}' (use {', '.join(SCENE_TYPES)})")
            continue
        for field in REQUIRED[kind_s]:
            present = items_of(scene) if field == "items" else scene.get(field)
            if not present:
                err("E_SCHEMA", f"{where} ({kind_s}): campo obrigatório ausente: {field}")

        title = str(scene.get("title", ""))
        if title:
            n_words = word_count(title)
            if n_words > 10:
                err("E_TITLE_LEN", f"{where}: título com {n_words} palavras (máximo 10)")
            elif n_words < 2 and kind_s != "cover":
                warn("W_TITLE_LEN", f"{where}: título com menos de 2 palavras")

        items = items_of(scene)
        if kind_s in ("steps", "cards"):
            # Limites medidos no render: etapas com texto cabem 4 em 1 coluna ou 6 em 2;
            # cards cabem 6 em 2 colunas (com ícone) ou 3 em 1 coluna. Listas maiores viram duas cenas.
            columns = int(scene.get("columns") or (1 if kind_s == "steps" else 2))
            if kind_s == "steps":
                if columns not in (1, 2):
                    err("E_SCHEMA", f"{where}: columns de steps deve ser 1 ou 2")
                limit = 6 if columns == 2 else 4
            else:
                if columns not in (1, 2):
                    err("E_SCHEMA", f"{where}: columns de cards deve ser 1 ou 2")
                limit = 6 if columns == 2 else 3
            if len(items) > limit:
                err("E_ITEMS_MAX",
                    f"{where}: {len(items)} itens com {columns} coluna(s); o máximo medido é {limit}. Divida em duas cenas")
            if len(items) < 2 and kind_s == "steps":
                err("E_ITEMS_MIN", f"{where}: etapas precisam de pelo menos 2 itens")
            if title and word_count(title) > 6:
                warn("W_TITLE_LINES", f"{where}: título com {word_count(title)} palavras tende a ocupar 3 linhas e reduzir o espaço dos itens")
            if kind_s == "cards":
                for item in items:
                    if item.get("icon") and word_count(str(item.get("text", ""))) > 8:
                        warn("W_CARD_TEXT", f"{where}: card com ícone e texto de mais de 8 palavras tende a estourar a altura")
            for item in items:
                if not item.get("label"):
                    err("E_SCHEMA", f"{where}: item sem label")
                    continue
                if word_count(str(item["label"])) > 10:
                    err("E_ITEM_LEN", f"{where}: rótulo '{str(item['label'])[:30]}…' com mais de 10 palavras")
                elif word_count(str(item["label"])) > 6:
                    warn("W_ITEM_LEN", f"{where}: rótulo com mais de 6 palavras")
                if item.get("text") and word_count(str(item["text"])) > 16:
                    warn("W_ITEM_TEXT", f"{where}: texto de apoio com mais de 16 palavras")
                if item.get("icon"):
                    icon = str(item["icon"])
                    if not (ICONS_DIR / f"{icon}.svg").is_file():
                        err("E_ASSET", f"{where}: ícone não existe em assets/icons: {icon}")

            # Número no título precisa bater com a quantidade de itens
            if title and items:
                match = re.search(r"\b(\d{1,2})\b", title)
                if match:
                    number = int(match.group(1))
                    if 2 <= number <= 20 and number != len(items):
                        err("E_NUMBER_MISMATCH",
                            f"{where}: título diz {number} mas há {len(items)} itens; ajuste o título ou os itens")

        if kind_s == "compare":
            for side in ("left", "right"):
                column = scene.get(side) or {}
                if not isinstance(column, dict) or not column.get("label"):
                    err("E_SCHEMA", f"{where}: {side} precisa de label")
                if isinstance(column, dict) and len(column.get("items", [])) > 6:
                    warn("W_ITEMS", f"{where}: coluna {side} com mais de 6 linhas")

        if kind_s == "image":
            src = scene.get("src")
            if src and not (spec_dir / str(src)).is_file():
                err("E_ASSET", f"{where}: imagem não encontrada: {src}")

        words = word_count(" ".join(scene_strings(scene)))
        if words > budget * 1.5:
            err("E_BUDGET", f"{where}: {words} palavras; orçamento do papel '{meta['role']}' é {budget}")
        elif words > budget:
            warn("W_BUDGET", f"{where}: {words} palavras; orçamento do papel '{meta['role']}' é {budget}")

        for key in ("title", "subtitle", "text", "note"):
            value = scene.get(key)
            if isinstance(value, str) and re.search(r"[\U0001F300-\U0001FAFF]", value):
                warn("W_EMOJI", f"{where}: emoji em {key}; confirme o suporte da fonte no render")

    # Linha do tempo e limites de arquivo
    try:
        rows = plan(spec)
    except (AttributeError, KeyError, TypeError, ValueError) as exc:
        err("E_SCHEMA", f"não foi possível calcular a linha do tempo: {exc}")
        rows = []
    total = sum(r["duration_ms"] for r in rows)
    if total > DURATION_HARD_MAX_MS:
        err("E_DURATION", f"duração total {total / 1000:.1f}s acima do limite de {DURATION_HARD_MAX_MS / 1000:.0f}s")
    elif total > DURATION_MAX_MS:
        warn("W_DURATION", f"duração total {total / 1000:.1f}s; a faixa de referência é até {DURATION_MAX_MS / 1000:.0f}s")
    elif total < DURATION_MIN_MS:
        warn("W_DURATION", f"duração total {total / 1000:.1f}s; abaixo de {DURATION_MIN_MS / 1000:.0f}s sobra pouco tempo de leitura")

    frames = total // max(1, int(meta["frame_ms"]))
    if frames > MAX_FRAMES:
        err("E_FRAMES", f"~{frames} quadros estimados; o limite é {MAX_FRAMES}. Aumente meta.frame_ms ou reduza esperas")

    loop = spec.get("loop") or {}
    end_hold = int(loop.get("end_hold_ms", END_HOLD_MS_MIN))
    if end_hold < END_HOLD_MS_MIN:
        err("E_LOOP_HOLD", f"loop.end_hold_ms = {end_hold} ms; o quadro final precisa de pelo menos {END_HOLD_MS_MIN} ms")

    if caption is not None:
        if len(caption) > CAPTION_MAX_CHARS:
            err("E_CAPTION_LENGTH", f"legenda com {len(caption)} caracteres; o limite de referência é {CAPTION_MAX_CHARS}")
        if kind == "keyword" and cta.get("keyword"):
            if normalize_text(str(cta["keyword"])) not in normalize_text(caption):
                err("E_CAPTION_KEYWORD",
                    f"a palavra-chave '{cta['keyword']}' do GIF não aparece na legenda; o pedido precisa ser o mesmo")
        if kind in ("follow", "save", "link") and not caption.strip():
            warn("W_CAPTION", "legenda vazia")

    return found


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Lint de roteiro para GIF de LinkedIn.")
    parser.add_argument("spec", help="caminho do roteiro JSON")
    parser.add_argument("--caption", help="arquivo .txt com a legenda do post, para checar coerência")
    args = parser.parse_args(argv)

    import json

    spec_path = Path(args.spec).resolve()
    try:
        spec = json.loads(spec_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"erro: não foi possível ler o roteiro: {exc}")
        return 2
    caption = None
    if args.caption:
        caption = Path(args.caption).read_text(encoding="utf-8")

    findings = lint(spec, spec_path.parent, caption)
    if not findings:
        print("lint: sem achados")
    for item in findings:
        print(f"{item.level}  {item.code:<20} {item.message}")
    errors = sum(1 for f in findings if f.level == "erro")
    warnings = len(findings) - errors
    print(f"lint: {errors} erro(s), {warnings} aviso(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    raise SystemExit(main())
