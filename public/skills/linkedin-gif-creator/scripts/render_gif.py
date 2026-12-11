#!/usr/bin/env python3
"""Renderiza um roteiro JSON em GIF animado.

Uso:
    python render_gif.py roteiro.json [--out PASTA] [--force]
    python render_gif.py --check          # verifica o ambiente (Pillow, Playwright, navegador)

Fluxo: lint -> HTML por cena -> quadros via Playwright (tempo controlado) -> dedupe -> GIF (Pillow).
Saídas em PASTA (padrão: ./gif-output/<nome-do-roteiro>/):
    <nome>.gif, report.json (auditoria por cena), alt-text.txt

Códigos de saída:
    0 ok | 2 lint com erros (use --force para ignorar) | 3 ambiente sem navegador/Pillow
    4 auditoria de layout com problemas (GIF gerado; revise o roteiro) | 5 GIF acima do limite
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import platform
import shutil
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from gifkit import MAX_FRAMES, MAX_GIF_BYTES, SAFE_PAD, SpecError, load_json, meta_of  # noqa: E402
from lint_spec import lint  # noqa: E402
from scenes import AUDIT_JS, alt_text, build_scenes  # noqa: E402


def check_environment() -> int:
    print(f"python: {platform.python_version()}")
    try:
        import PIL
        print(f"pillow: {PIL.__version__}")
    except ImportError:
        print("pillow: AUSENTE (pip install -r scripts/requirements.txt)")
        return 3
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("playwright: AUSENTE (pip install -r scripts/requirements.txt)")
        return 3
    try:
        with sync_playwright() as p:
            browser = launch_browser(p)
            version = browser.version
            browser.close()
        print(f"navegador: ok ({version})")
        return 0
    except Exception as exc:  # noqa: BLE001 - mostramos a causa ao usuário
        print(f"navegador: falhou ({str(exc).splitlines()[0]})")
        print("Rode: python -m playwright install chromium")
        return 3


def launch_browser(p):
    """Tenta o Chromium do Playwright, depois Chrome e Edge instalados no sistema."""
    errors = []
    for kwargs in ({}, {"channel": "chrome"}, {"channel": "msedge"}):
        try:
            return p.chromium.launch(headless=True, **kwargs)
        except Exception as exc:  # noqa: BLE001
            errors.append(str(exc).splitlines()[0] if str(exc) else type(exc).__name__)
    raise RuntimeError("; ".join(errors))


VISIBLE_TEXT_JS = r"""() => {
  const frame = document.getElementById('frame');
  const walker = document.createTreeWalker(frame, NodeFilter.SHOW_TEXT);
  const parts = [];
  let node;
  while ((node = walker.nextNode())) {
    const parent = node.parentElement;
    if (!parent) continue;
    let visible = true;
    let effectiveOpacity = 1;
    for (let el = parent; el && el !== frame.parentElement; el = el.parentElement) {
      const style = getComputedStyle(el);
      const opacity = Number(style.opacity);
      effectiveOpacity *= Number.isFinite(opacity) ? opacity : 1;
      if (el.hidden || style.display === 'none' || style.visibility !== 'visible') {
        visible = false;
        break;
      }
    }
    if (!visible || effectiveOpacity <= 0.01) continue;
    const range = document.createRange();
    range.selectNodeContents(node);
    const box = range.getBoundingClientRect();
    if (box.width === 0 || box.height === 0) continue;
    let group = parent;
    for (let el = parent; el && el !== frame; el = el.parentElement) {
      const display = getComputedStyle(el).display;
      if (['block', 'flex', 'grid', 'flow-root', 'list-item', 'table'].includes(display)) {
        group = el;
        break;
      }
    }
    const value = node.textContent || '';
    if (!value) continue;
    const previous = parts[parts.length - 1];
    if (previous && previous.group === group) previous.text += value;
    else parts.push({group, text: value});
  }
  const text = parts.map((part) => part.text).join(' ').replace(/\s+/g, ' ').trim();
  return {text, characters: Array.from(text).length};
}"""


def render(spec_path: Path, out_dir: Path, force: bool) -> int:
    try:
        from PIL import Image
        from playwright.sync_api import sync_playwright
    except ImportError as exc:
        print(f"erro: dependência ausente ({exc.name}). Rode: python -m pip install -r scripts/requirements.txt")
        return 3

    try:
        spec = load_json(spec_path)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"erro: roteiro ilegível: {exc}")
        return 2

    findings = lint(spec, spec_path.parent)
    for item in findings:
        print(f"{item.level}  {item.code:<20} {item.message}")
    errors = [f for f in findings if f.level == "erro"]
    if errors and not force:
        print("Render cancelado: corrija os erros do lint (ou use --force).")
        return 2

    try:
        scenes = build_scenes(spec, spec_path.parent)
    except (SpecError, KeyError, TypeError, ValueError) as exc:
        print(f"erro: não foi possível montar as cenas: {exc}")
        return 2

    meta = meta_of(spec)
    width, height = meta["size"]
    step = int(meta["frame_ms"])
    out_dir.mkdir(parents=True, exist_ok=True)
    work = Path(tempfile.mkdtemp(prefix="linkedin-gif-"))

    frames: list[list] = []  # [hash, imagem RGB, duração ms]
    audits: list[dict] = []
    visible_text_states: list[dict] = []
    sampled_frame_index = 0
    timeline_offset_ms = 0
    try:
        with sync_playwright() as p:
            try:
                browser = launch_browser(p)
            except Exception as exc:  # noqa: BLE001
                print(f"erro: navegador indisponível ({exc}). Rode: python render_gif.py --check")
                return 3
            page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=1)
            for scene in scenes:
                html_file = work / f"scene-{scene['index']}.html"
                html_file.write_text(scene["html"], encoding="utf-8")
                page.goto(html_file.as_uri(), wait_until="load")
                page.evaluate("document.fonts.ready.then(() => true)")

                duration = int(scene["duration_ms"])
                scene_offset_ms = timeline_offset_ms
                page.evaluate("t => window.setT(t)", duration)
                issues = page.evaluate(AUDIT_JS, SAFE_PAD)
                audits.append({
                    "index": scene["index"], "type": scene["type"],
                    "duration_ms": duration, "words": scene["words"], "issues": issues,
                })

                # Amostra a grade de frame_ms e também os instantes-chave da cena (fim das revelações),
                # para que a duração de cada bloco seja exata.
                times = sorted(set(range(0, duration, step)) | set(scene["key_times"]))
                for n, t in enumerate(times):
                    page.evaluate("t => window.setT(t)", t)
                    nxt = times[n + 1] if n + 1 < len(times) else duration
                    length = nxt - t
                    state = page.evaluate(VISIBLE_TEXT_JS)
                    global_start = scene_offset_ms + t
                    global_end = scene_offset_ms + nxt
                    if (visible_text_states
                            and visible_text_states[-1]["scene_index"] == scene["index"]
                            and visible_text_states[-1]["text"] == state["text"]):
                        visible_text_states[-1]["scene_end_ms"] = nxt
                        visible_text_states[-1]["end_ms"] = global_end
                        visible_text_states[-1]["sampled_frame_end"] = sampled_frame_index + 1
                    else:
                        visible_text_states.append({
                            "scene_index": scene["index"],
                            "sampled_frame_start": sampled_frame_index + 1,
                            "sampled_frame_end": sampled_frame_index + 1,
                            "scene_start_ms": t,
                            "scene_end_ms": nxt,
                            "start_ms": global_start,
                            "end_ms": global_end,
                            "text": state["text"],
                            "characters": state["characters"],
                            "method": "DOM renderizado; pontos de código Unicode após normalizar espaços; inclui texto com opacidade efetiva acima de 1%; sem OCR",
                        })
                    sampled_frame_index += 1
                    shot = page.locator("#frame").screenshot(type="png")
                    img = Image.open(io.BytesIO(shot)).convert("RGB")
                    key = hashlib.blake2b(img.tobytes(), digest_size=16).digest()
                    if frames and frames[-1][0] == key:
                        frames[-1][2] += length
                    else:
                        frames.append([key, img, length])
                timeline_offset_ms += duration
            browser.close()
    finally:
        shutil.rmtree(work, ignore_errors=True)

    if len(frames) > MAX_FRAMES:
        print(f"erro: {len(frames)} quadros únicos; o limite é {MAX_FRAMES}")
        return 5

    # Paleta global: uma só para o GIF inteiro. Paleta por quadro multiplica o tamanho.
    # 255 cores deixam o índice 255 livre para a transparência da codificação diferencial.
    k = min(len(frames), 8)
    picks = [frames[round(i * (len(frames) - 1) / max(k - 1, 1))][1] for i in range(k)]
    montage = Image.new("RGB", (picks[0].width, picks[0].height * k))
    for i, im in enumerate(picks):
        montage.paste(im, (0, i * im.height))
    palette = montage.quantize(colors=255, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    palette_frames = [img.quantize(palette=palette, dither=Image.Dither.NONE) for _, img, _ in frames]
    durations = [int(d) for *_, d in frames]
    name = spec_path.stem
    gif_path = out_dir / f"{name}.gif"
    # optimize=True: em cada quadro, os pixels iguais ao anterior viram transparentes e só a área
    # que mudou é regravada. Sem isso, animações com muito movimento passam do limite de 5 MB.
    palette_frames[0].save(
        gif_path, save_all=True, append_images=palette_frames[1:],
        duration=durations, loop=0, optimize=True,
    )
    size = gif_path.stat().st_size
    total_ms = sum(durations)

    alt = alt_text(spec)
    (out_dir / "alt-text.txt").write_text(alt + "\n", encoding="utf-8")

    layout_issues = sum(len(a["issues"]) for a in audits)
    report = {
        "gif": str(gif_path),
        "size_bytes": size,
        "size_ok": size <= MAX_GIF_BYTES,
        "frames_unique": len(frames),
        "duration_ms": total_ms,
        "dimensions": [width, height],
        "scenes": audits,
        "visible_text_states": visible_text_states,
        "visible_chars_max": max((state["characters"] for state in visible_text_states), default=0),
        "text_count_scope": "O contador cobre texto DOM visível com opacidade efetiva acima de 1%, inclusive fades. Texto em canvas, screenshot, vídeo, imagem ou ilustração não é contado; confira com OCR e inspeção visual. A presença contada não garante legibilidade.",
        "text_count_convention": "Unicode code points; espaços consecutivos normalizados; espaços entre palavras e pontuação incluídos.",
        "lint": [{"level": f.level, "code": f.code, "message": f.message} for f in findings],
        "alt_text": alt,
    }
    (out_dir / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"gif: {gif_path}")
    print(f"texto visível: máximo de {report['visible_chars_max']} caracteres; {len(visible_text_states)} estados textuais")
    print(f"tamanho: {size / 1024:.0f} KB (limite {MAX_GIF_BYTES // 1024 // 1024} MB) | quadros: {len(frames)} | duração: {total_ms / 1000:.1f}s")
    for audit in audits:
        for issue in audit["issues"]:
            print(f"auditoria cena {audit['index'] + 1}: {issue}")
    if size > MAX_GIF_BYTES:
        print("erro: GIF acima do limite de tamanho. Reduza cores de conteúdo, quadros ou cenas.")
        return 5
    if layout_issues:
        print("auditoria: há problemas de layout. Corrija o roteiro e renderize de novo.")
        return 4
    print("auditoria: sem problemas de layout.")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Renderiza roteiro JSON em GIF de LinkedIn.")
    parser.add_argument("spec", nargs="?", help="caminho do roteiro JSON")
    parser.add_argument("--out", help="pasta de saída")
    parser.add_argument("--force", action="store_true", help="renderiza mesmo com erros de lint")
    parser.add_argument("--check", action="store_true", help="verifica o ambiente de render e sai")
    args = parser.parse_args(argv)

    if args.check:
        return check_environment()
    if not args.spec:
        parser.error("informe o roteiro JSON ou use --check")
    spec_path = Path(args.spec).resolve()
    out_dir = Path(args.out).resolve() if args.out else Path.cwd() / "gif-output" / spec_path.stem
    return render(spec_path, out_dir, args.force)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    raise SystemExit(main())
