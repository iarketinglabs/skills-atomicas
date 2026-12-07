"""Utilitários compartilhados do linkedin-gif-creator.

Somente biblioteca padrão. Pillow e Playwright ficam restritos a render_gif.py e qa_gif.py.
"""
from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
THEMES_DIR = SKILL_DIR / "assets" / "themes"
ICONS_DIR = SKILL_DIR / "assets" / "icons"
BASE_CSS_PATH = SKILL_DIR / "assets" / "templates" / "base.css"

ALLOWED_SIZES = ((1080, 1350), (1080, 1080))
SAFE_PAD = 65            # ~6% de 1080 px: margem segura
MOBILE_WIDTH = 360       # largura de prévia do feed móvel usada no QA
FRAME_MS_DEFAULT = 100
FRAME_MS_RANGE = (20, 200)
HOLD_MS_DEFAULT = 1400
END_HOLD_MS_MIN = 2500   # o último quadro precisa ficar legível antes do reinício
MAX_GIF_BYTES = 5 * 1024 * 1024  # limite conservador (ver runtime-and-limits.md)
MAX_FRAMES = 250
DURATION_MIN_MS = 6000
DURATION_MAX_MS = 15000
DURATION_HARD_MAX_MS = 30000
CAPTION_MAX_CHARS = 3000

ROLE_WORD_BUDGET = {"framework": 90, "lista": 110, "demo": 70, "declaracao": 30}
SCENE_TYPES = ("cover", "steps", "cards", "compare", "stat", "statement", "image")
CTA_KINDS = ("keyword", "follow", "save", "link", "none")
TYPE_SCALE_DEFAULT = {
    "cover": 124, "title": 96, "statement": 88, "subtitle": 46,
    "item": 48, "text": 38, "note": 30, "stat": 240,
}
# Tamanho mínimo em px no arquivo final de 1080 px. Em 360 px cada 3 px vira 1 px.
# Essencial (título, rótulo, texto de apoio): 36 px = 12 px no celular.
# Secundário (nota, handle): 30 px = 10 px no celular.
MIN_SIZE = {
    "title": 56, "cover": 56, "statement": 56, "subtitle": 36, "item": 36,
    "text": 36, "note": 30, "stat": 36,
}
# Pares de cores do tema e razão de contraste mínima (WCAG AA ou melhor).
CONTRAST_PAIRS = (
    ("ink", "bg", 7.0), ("ink", "surface", 7.0),
    ("muted", "bg", 4.5), ("muted", "surface", 4.5),
    ("accent_ink", "accent", 4.5), ("accent", "bg", 3.0),
)
ICON_NAME = re.compile(r"^[a-z0-9-]+$")


class SpecError(Exception):
    """Roteiro ou recurso inválido de forma que impede a montagem."""


def load_json(path: Path) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def load_theme(name: str) -> dict:
    path = THEMES_DIR / f"{name}.json"
    if not path.is_file():
        raise SpecError(f"tema desconhecido: {name}")
    return load_json(path)


def resolve_brand(spec: dict) -> dict:
    brand = spec.get("brand") or {}
    theme = load_theme(brand.get("theme", "ink"))
    tokens = {**theme["tokens"], **(brand.get("tokens") or {})}
    fonts = {**theme.get("fonts", {}), **(brand.get("fonts") or {})}
    return {
        "tokens": tokens,
        "fonts": fonts,
        "weight_title": theme.get("weight_title", 800),
        "handle": brand.get("handle", ""),
    }


def meta_of(spec: dict) -> dict:
    meta = dict(spec.get("meta") or {})
    size = meta.get("size", [1080, 1350])
    meta["size"] = [int(size[0]), int(size[1])]
    meta.setdefault("role", "framework")
    meta.setdefault("frame_ms", FRAME_MS_DEFAULT)
    meta.setdefault("hold_ms", HOLD_MS_DEFAULT)
    meta.setdefault("lang", "pt-BR")
    meta.setdefault("reference", False)
    scale = dict(TYPE_SCALE_DEFAULT)
    scale.update(meta.get("type_scale") or {})
    meta["type_scale"] = scale
    return meta


def items_of(scene: dict) -> list[dict]:
    out = []
    for raw in scene.get("items") or []:
        if isinstance(raw, str):
            out.append({"label": raw})
        elif isinstance(raw, dict):
            out.append(dict(raw))
    return out


def scene_strings(scene: dict) -> list[str]:
    """Textos visíveis de uma cena (sem CTA e handle), usados em contagem e lint."""
    out: list[str] = []
    for key in ("kicker", "title", "subtitle", "text", "value", "label", "note", "caption"):
        if isinstance(scene.get(key), str):
            out.append(scene[key])
    for item in items_of(scene):
        out.append(str(item.get("label", "")))
        if item.get("text"):
            out.append(str(item["text"]))
    for side in ("left", "right"):
        column = scene.get(side)
        if isinstance(column, dict):
            out.append(str(column.get("label", "")))
            out.extend(str(x) for x in column.get("items", []))
    return [s for s in out if s]


def word_count(text: str) -> int:
    return len(re.findall(r"\S+", text or ""))


def normalize_text(text: str) -> str:
    decomposed = unicodedata.normalize("NFD", text or "")
    return "".join(c for c in decomposed if unicodedata.category(c) != "Mn").lower()


def hex_to_rgb(value: str) -> tuple[int, int, int]:
    v = value.lstrip("#")
    if len(v) == 3:
        v = "".join(c * 2 for c in v)
    return tuple(int(v[i:i + 2], 16) for i in (0, 2, 4))


def relative_luminance(hex_color: str) -> float:
    def channel(c: int) -> float:
        c /= 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = hex_to_rgb(hex_color)
    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)


def contrast_ratio(a: str, b: str) -> float:
    light, dark = sorted((relative_luminance(a), relative_luminance(b)), reverse=True)
    return (light + 0.05) / (dark + 0.05)


def theme_contrast_failures(tokens: dict) -> list[tuple[str, str, float, float]]:
    failures = []
    for fg, bg, need in CONTRAST_PAIRS:
        if fg not in tokens or bg not in tokens:
            continue
        ratio = contrast_ratio(tokens[fg], tokens[bg])
        if ratio < need:
            failures.append((fg, bg, round(ratio, 2), need))
    return failures


def read_icon(name: str) -> str:
    if not ICON_NAME.match(name or ""):
        raise SpecError(f"nome de ícone inválido: {name!r}")
    path = ICONS_DIR / f"{name}.svg"
    if not path.is_file():
        raise SpecError(f"ícone não encontrado: {name}")
    svg = path.read_text(encoding="utf-8").strip()
    return svg.replace("<svg ", '<svg class="icon" aria-hidden="true" ', 1)
