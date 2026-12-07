"""Monta o HTML de cada cena e calcula a linha do tempo (sem navegador).

Cada cena é uma página HTML própria. A animação é controlada por window.setT(t), em milissegundos.
Assim o render é determinístico: o mesmo roteiro gera sempre os mesmos quadros.
"""
from __future__ import annotations

import html as html_lib
from pathlib import Path

from gifkit import (
    BASE_CSS_PATH, END_HOLD_MS_MIN, MIN_SIZE, SAFE_PAD, SpecError,
    items_of, meta_of, read_icon, resolve_brand, scene_strings, word_count,
)

START_MS = 350            # primeiro elemento animado aparece aqui
FADE_MS = 220             # duração do fade de cada elemento
ITEM_STEP_FOCUS_MS = 700  # intervalo entre etapas com destaque sequencial
ITEM_STEP_MS = 450        # intervalo entre cards sem destaque
COLUMN_GAP_MS = 350       # atraso da segunda coluna de comparação
STAT_LABEL_MS = 450       # atraso do rótulo depois do número


def esc(value) -> str:
    return html_lib.escape(str(value), quote=True)


# ---------------------------------------------------------------- linha do tempo

def schedule(scene: dict, meta: dict) -> tuple[list[int], int]:
    """Retorna (instantes de revelação, instante em que a parte animada termina)."""
    kind = scene.get("type")
    if kind == "steps":
        items = items_of(scene)
        focus = bool(scene.get("focus", True))
        step = int(scene.get("step_ms", ITEM_STEP_FOCUS_MS if focus else ITEM_STEP_MS))
        ats = [START_MS + i * step for i in range(len(items))]
        end = (ats[-1] + (step if focus else FADE_MS)) if ats else 0
        return ats, end
    if kind == "cards":
        n = len(items_of(scene))
        ats = [START_MS + i * ITEM_STEP_MS for i in range(n)]
        return ats, (ats[-1] + FADE_MS) if ats else 0
    if kind == "compare":
        ats = [START_MS, START_MS + COLUMN_GAP_MS]
        return ats, ats[-1] + FADE_MS
    if kind == "stat":
        ats = [START_MS, START_MS + STAT_LABEL_MS]
        return ats, ats[-1] + FADE_MS
    if kind == "image":
        return [START_MS], START_MS + FADE_MS
    return [], 0  # cover e statement: sem revelação, só a espera final


def scene_duration(scene: dict, meta: dict, is_last: bool, end_hold: int) -> int:
    _, end = schedule(scene, meta)
    hold = int(scene.get("hold_ms", meta["hold_ms"]))
    if is_last:
        hold = max(hold, end_hold)
    return end + hold


def plan(spec: dict) -> list[dict]:
    """Duração e contagem de palavras de cada cena, sem montar HTML."""
    meta = meta_of(spec)
    scenes = spec["scenes"]
    loop = spec.get("loop") or {}
    end_hold = max(int(loop.get("end_hold_ms", END_HOLD_MS_MIN)), END_HOLD_MS_MIN)
    rows = []
    for i, scene in enumerate(scenes):
        rows.append({
            "index": i,
            "type": scene.get("type"),
            "duration_ms": scene_duration(scene, meta, i == len(scenes) - 1, end_hold),
            "words": word_count(" ".join(scene_strings(scene))),
        })
    return rows


# ---------------------------------------------------------------- blocos de HTML

def _header(scene: dict, cover: bool = False) -> str:
    parts = []
    if scene.get("kicker"):
        parts.append(f'<p class="kicker" data-min="{MIN_SIZE["text"]}">{esc(scene["kicker"])}</p>')
    if scene.get("title"):
        cls = "title cover" if cover else "title"
        floor = MIN_SIZE["cover"] if cover else MIN_SIZE["title"]
        parts.append(f'<h1 class="{cls}" data-min="{floor}">{esc(scene["title"])}</h1>')
    if scene.get("subtitle"):
        parts.append(f'<p class="subtitle" data-min="{MIN_SIZE["subtitle"]}">{esc(scene["subtitle"])}</p>')
    return f'<header class="head">{"".join(parts)}</header>' if parts else ""


def _label_text(item: dict) -> str:
    parts = [f'<p class="label" data-min="{MIN_SIZE["item"]}">{esc(item.get("label", ""))}</p>']
    if item.get("text"):
        parts.append(f'<p class="text" data-min="{MIN_SIZE["text"]}">{esc(item["text"])}</p>')
    return "".join(parts)


def _note(scene: dict) -> str:
    if not scene.get("note"):
        return ""
    return f'<p class="note" data-min="{MIN_SIZE["note"]}">{esc(scene["note"])}</p>'


def _cover(scene, meta, spec_dir):
    return "", _header(scene, cover=True)


def _steps(scene, meta, spec_dir):
    items = items_of(scene)
    ats, end = schedule(scene, meta)
    focus = bool(scene.get("focus", True))
    rows = []
    for i, item in enumerate(items):
        step_attr = f' data-step="{i}"' if focus else ""
        rows.append(
            f'<div class="item" data-at="{ats[i]}"{step_attr}>'
            f'<div class="badge">{i + 1}</div>'
            f'<div class="item-body">{_label_text(item)}</div></div>'
        )
    until = f' data-focus-until="{end}"' if focus and items else ""
    if int(scene.get("columns") or 1) == 2:
        return _header(scene), f'<div class="grid cols-2"{until}>{"".join(rows)}</div>'
    return _header(scene), f'<div class="items"{until}>{"".join(rows)}</div>'


def _cards(scene, meta, spec_dir):
    items = items_of(scene)
    ats, _ = schedule(scene, meta)
    cols = int(scene.get("columns") or 2)
    cards = []
    for i, item in enumerate(items):
        icon = f'<div class="icon-wrap">{read_icon(item["icon"])}</div>' if item.get("icon") else ""
        cards.append(
            f'<div class="item card" data-at="{ats[i]}">{icon}'
            f'<div class="item-body">{_label_text(item)}</div></div>'
        )
    return _header(scene), f'<div class="grid cols-{cols}">{"".join(cards)}</div>'


def _compare(scene, meta, spec_dir):
    ats, _ = schedule(scene, meta)

    def column(side: str, css: str, at: int) -> str:
        data = scene[side]
        lis = "".join(f'<li data-min="{MIN_SIZE["text"]}">{esc(x)}</li>' for x in data.get("items", []))
        return (
            f'<section class="col {css}" data-at="{at}">'
            f'<h2 class="col-title" data-min="{MIN_SIZE["text"]}">{esc(data.get("label", ""))}</h2>'
            f'<ul class="col-list">{lis}</ul></section>'
        )

    body = f'<div class="compare">{column("left", "left", ats[0])}{column("right", "right", ats[1])}</div>'
    return _header(scene), body


def _stat(scene, meta, spec_dir):
    ats, _ = schedule(scene, meta)
    body = (
        '<div class="stat">'
        f'<p class="stat-value" data-at="{ats[0]}" data-min="{MIN_SIZE["stat"]}">{esc(scene["value"])}</p>'
        f'<p class="stat-label" data-at="{ats[1]}" data-min="{MIN_SIZE["item"]}">{esc(scene["label"])}</p>'
        f'{_note(scene)}</div>'
    )
    return _header(scene), body


def _statement(scene, meta, spec_dir):
    body = f'<p class="statement" data-min="{MIN_SIZE["statement"]}">{esc(scene["text"])}</p>{_note(scene)}'
    return _header(scene), body


def _image(scene, meta, spec_dir):
    ats, _ = schedule(scene, meta)
    path = (Path(spec_dir) / scene["src"]).resolve()
    if not path.is_file():
        raise SpecError(f"imagem não encontrada: {scene['src']}")
    caption = ""
    if scene.get("caption"):
        caption = f'<figcaption class="note" data-min="{MIN_SIZE["note"]}">{esc(scene["caption"])}</figcaption>'
    alt = scene.get("alt") or scene.get("title") or "Imagem"
    body = f'<figure class="image" data-at="{ats[0]}"><img src="{esc(path.as_uri())}" alt="{esc(alt)}">{caption}</figure>'
    return _header(scene), body


BUILDERS = {
    "cover": _cover, "steps": _steps, "cards": _cards, "compare": _compare,
    "stat": _stat, "statement": _statement, "image": _image,
}


# ---------------------------------------------------------------- página

TIMELINE_JS = """
(function () {
  var FADE = __FADE__;
  window.setT = function (t) {
    var nodes = document.querySelectorAll('[data-at]');
    for (var i = 0; i < nodes.length; i++) {
      var el = nodes[i];
      var at = parseFloat(el.getAttribute('data-at')) || 0;
      var p = Math.max(0, Math.min(1, (t - at) / FADE));
      el.style.opacity = String(p);
      el.style.transform = 'translateY(' + ((1 - p) * 16).toFixed(2) + 'px)';
    }
    var box = document.querySelector('[data-focus-until]');
    var steps = document.querySelectorAll('[data-step]');
    if (box && steps.length) {
      var until = parseFloat(box.getAttribute('data-focus-until')) || 0;
      var focusing = t < until;
      var active = -1;
      for (var j = 0; j < steps.length; j++) {
        if (t >= parseFloat(steps[j].getAttribute('data-at'))) { active = j; }
      }
      for (var k = 0; k < steps.length; k++) {
        var at2 = parseFloat(steps[k].getAttribute('data-at'));
        steps[k].classList.toggle('on', focusing && k === active);
        steps[k].classList.toggle('dim', focusing && t >= at2 && k !== active);
      }
    }
  };
  window.setT(0);
})();
""".replace("__FADE__", str(FADE_MS))

# Executado no navegador depois de setT(fim da cena). Retorna lista de problemas.
AUDIT_JS = """(pad) => {
  const frame = document.getElementById('frame');
  const f = frame.getBoundingClientRect();
  const issues = [];
  document.querySelectorAll('[data-min]').forEach((el) => {
    const px = parseFloat(getComputedStyle(el).fontSize);
    const min = parseFloat(el.getAttribute('data-min'));
    const label = (el.textContent || '').trim().slice(0, 48);
    if (px + 0.5 < min) issues.push(`fonte ${px.toFixed(0)}px abaixo de ${min}px: "${label}"`);
    const r = el.getBoundingClientRect();
    if (r.width === 0 && r.height === 0) return;
    if (r.left < f.left + pad - 2 || r.right > f.right - pad + 2 ||
        r.top < f.top + pad - 2 || r.bottom > f.bottom - pad + 2) {
      issues.push(`fora da margem segura: "${label}"`);
    }
  });
  document.querySelectorAll('.item, .col, .body, .stat, .grid, .items').forEach((el) => {
    if (el.scrollHeight > el.clientHeight + 2 || el.scrollWidth > el.clientWidth + 2) {
      issues.push(`transbordo em ${el.className}`);
    }
  });
  if (frame.scrollHeight > frame.clientHeight + 2) issues.push('cena com transbordo vertical');
  return issues;
}"""


def root_vars(meta: dict, brand: dict) -> str:
    w, h = meta["size"]
    scale = meta["type_scale"]
    fonts = brand["fonts"]
    values = {
        "--w": f"{w}px", "--h": f"{h}px", "--pad": f"{SAFE_PAD}px",
        "--title-size": f"{scale['title']}px", "--cover-size": f"{scale['cover']}px",
        "--subtitle-size": f"{scale['subtitle']}px", "--item-size": f"{scale['item']}px",
        "--text-size": f"{scale['text']}px", "--note-size": f"{scale['note']}px",
        "--stat-size": f"{scale['stat']}px", "--statement-size": f"{scale['statement']}px",
        "--font-title": fonts.get("title", "sans-serif"),
        "--font-body": fonts.get("body", "sans-serif"),
        "--weight-title": str(brand["weight_title"]),
    }
    for key, value in brand["tokens"].items():
        values[f"--{key.replace('_', '-')}"] = value
    return ";".join(f"{k}:{v}" for k, v in values.items())


def footer_html(brand: dict, cta: dict) -> str:
    handle = brand.get("handle") or ""
    left = f'<span class="handle" data-min="{MIN_SIZE["note"]}">{esc(handle)}</span>' if handle else "<span></span>"
    label = cta_label(cta, handle)
    right = f'<span class="cta" data-min="{MIN_SIZE["text"]}">{esc(label)}</span>' if label else ""
    return f'<footer class="foot">{left}{right}</footer>'


def cta_label(cta: dict, handle: str) -> str:
    kind = cta.get("kind", "none")
    if kind == "none":
        return ""
    if cta.get("label"):
        return str(cta["label"])
    if kind == "keyword":
        return f"Comente {cta.get('keyword', '')}".strip()
    if kind == "follow":
        return f"Siga {handle}" if handle else "Siga para mais"
    if kind == "save":
        return "Salve este post"
    return "Veja o link na legenda"


def page(meta: dict, brand: dict, scene_type: str, head: str, body: str, footer: str, base_css: str) -> str:
    w, h = meta["size"]
    return (
        "<!doctype html>\n"
        f'<html lang="{esc(meta["lang"])}"><head><meta charset="utf-8">\n'
        f'<meta name="viewport" content="width={w}">\n'
        f"<style>:root{{{root_vars(meta, brand)}}}\n{base_css}</style></head>\n"
        f'<body><main id="frame" class="frame" data-scene="{esc(scene_type)}">'
        f'{head}<div class="body">{body}</div>{footer}</main>\n'
        f"<script>{TIMELINE_JS}</script></body></html>\n"
    )


# ---------------------------------------------------------------- API pública

def key_times(scene: dict, meta: dict, duration: int) -> list[int]:
    """Instantes em que algo muda na cena. O render amostra exatamente neles."""
    ats, end = schedule(scene, meta)
    times = {0, end} | set(ats) | {a + FADE_MS for a in ats}
    return sorted(t for t in times if 0 <= t < duration)


def build_scenes(spec: dict, spec_dir: Path) -> list[dict]:
    meta = meta_of(spec)
    brand = resolve_brand(spec)
    cta = spec.get("cta") or {"kind": "none"}
    base_css = BASE_CSS_PATH.read_text(encoding="utf-8")
    footer = footer_html(brand, cta)
    timing = plan(spec)
    out = []
    for i, scene in enumerate(spec["scenes"]):
        head, body = BUILDERS[scene["type"]](scene, meta, spec_dir)
        out.append({
            "index": i,
            "type": scene["type"],
            "duration_ms": timing[i]["duration_ms"],
            "words": timing[i]["words"],
            "key_times": key_times(scene, meta, timing[i]["duration_ms"]),
            "html": page(meta, brand, scene["type"], head, body, footer, base_css),
        })
    return out


def alt_text(spec: dict) -> str:
    """Texto alternativo gerado do roteiro. Revise antes de publicar."""
    parts = []
    for scene in spec.get("scenes", []):
        if scene.get("title"):
            parts.append(str(scene["title"]).rstrip("."))
        for item in items_of(scene):
            if item.get("label"):
                parts.append(str(item["label"]).rstrip("."))
        if scene.get("text"):
            parts.append(str(scene["text"]).rstrip("."))
    text = "Animação para post de LinkedIn: " + "; ".join(parts) + "."
    return text[:1000]
