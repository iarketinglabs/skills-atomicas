#!/usr/bin/env python3
"""QA de um GIF já renderizado: arquivo, quadros, loop, quadro final e prévia de celular.

Uso:
    python qa_gif.py arquivo.gif [--out PASTA]

Saídas em PASTA (padrão: pasta do GIF, subpasta qa/):
    qa-report.json      métricas e avisos
    preview-360.png     primeiro quadro na largura de 360 px (feed móvel)
    contact-sheet.png   até 12 quadros espaçados, para revisar a sequência

Código de saída: 0 sem avisos graves; 1 com avisos graves; 2 arquivo ilegível.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from gifkit import ALLOWED_SIZES, END_HOLD_MS_MIN, MAX_FRAMES, MAX_GIF_BYTES, MOBILE_WIDTH  # noqa: E402


def analyze(gif_path: Path, out_dir: Path) -> tuple[dict, int]:
    from PIL import Image, ImageChops, ImageSequence, ImageStat

    im = Image.open(gif_path)
    width, height = im.size
    frames, durations, hashes = [], [], []
    for frame in ImageSequence.Iterator(im):
        rgb = frame.convert("RGB")
        frames.append(rgb.copy())
        durations.append(int(frame.info.get("duration", 100)))
        hashes.append(hashlib.blake2b(rgb.tobytes(), digest_size=16).hexdigest())

    size_bytes = gif_path.stat().st_size
    total_ms = sum(durations)

    # Quadro final: quanto tempo o último quadro fica parado antes do reinício
    final_hold = 0
    for h, d in zip(reversed(hashes), reversed(durations)):
        if h != hashes[-1]:
            break
        final_hold += d

    def mostly_blank(img) -> bool:
        small = img.resize((120, 150))
        colors = small.getcolors(maxcolors=120 * 150) or []
        if not colors:
            return False
        top = max(count for count, _ in colors)
        return top / (120 * 150) > 0.97

    first_small = frames[0].resize((120, 150))
    last_small = frames[-1].resize((120, 150))
    seam_diff = sum(ImageStat.Stat(ImageChops.difference(first_small, last_small)).mean) / 3

    warnings: list[dict] = []
    severe = False

    def warn(code: str, msg: str, is_severe: bool = False) -> None:
        nonlocal severe
        warnings.append({"code": code, "message": msg, "severe": is_severe})
        severe = severe or is_severe

    if size_bytes > MAX_GIF_BYTES:
        warn("W_SIZE", f"{size_bytes / 1024 / 1024:.1f} MB acima do limite de 5 MB", True)
    if len(frames) > MAX_FRAMES:
        warn("W_FRAMES", f"{len(frames)} quadros; o limite de referência é {MAX_FRAMES}", True)
    if (width, height) not in ALLOWED_SIZES:
        warn("W_DIMENSIONS", f"dimensão {width}x{height} fora de 1080x1350 ou 1080x1080")
    if final_hold < END_HOLD_MS_MIN:
        warn("W_FINAL_HOLD", f"quadro final fica {final_hold} ms parado; recomendado ≥ {END_HOLD_MS_MIN} ms")
    if im.info.get("loop") is None:
        warn("W_LOOP", "GIF sem informação de loop; confirme que ele se repete no feed", False)
    if mostly_blank(frames[0]):
        warn("W_BLANK_FIRST", "primeiro quadro quase vazio; a capa precisa mostrar título e promessa", True)
    if mostly_blank(frames[-1]):
        warn("W_BLANK_LAST", "último quadro quase vazio; o reinício cai numa tela vazia", True)
    if min(durations) < 20:
        warn("W_DELAY", "quadro com menos de 20 ms; navegadores tratam como 100 ms")

    out_dir.mkdir(parents=True, exist_ok=True)
    preview = frames[0].resize((MOBILE_WIDTH, round(MOBILE_WIDTH * height / width)), Image.Resampling.LANCZOS)
    preview.save(out_dir / "preview-360.png")

    picks = sorted({round(i * (len(frames) - 1) / 11) for i in range(12)}) if len(frames) > 1 else [0]
    cell_w = 270
    cell_h = round(cell_w * height / width)
    cols = 4
    rows = (len(picks) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (cell_w + 12) + 12, rows * (cell_h + 12) + 12), (128, 128, 128))
    for n, idx in enumerate(picks):
        thumb = frames[idx].resize((cell_w, cell_h), Image.Resampling.LANCZOS)
        x = 12 + (n % cols) * (cell_w + 12)
        y = 12 + (n // cols) * (cell_h + 12)
        sheet.paste(thumb, (x, y))
    sheet.save(out_dir / "contact-sheet.png")

    report = {
        "gif": str(gif_path),
        "size_bytes": size_bytes,
        "dimensions": [width, height],
        "frames": len(frames),
        "duration_ms": total_ms,
        "loop": im.info.get("loop"),
        "final_hold_ms": final_hold,
        "first_last_diff": round(seam_diff, 2),
        "contact_sheet_frames": picks,
        "warnings": warnings,
        "severe": severe,
    }
    (out_dir / "qa-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    return report, (1 if severe else 0)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="QA de GIF de LinkedIn.")
    parser.add_argument("gif", help="arquivo .gif")
    parser.add_argument("--out", help="pasta de saída (padrão: qa/ ao lado do GIF)")
    args = parser.parse_args(argv)

    gif = Path(args.gif).resolve()
    if not gif.is_file():
        print(f"erro: arquivo não encontrado: {gif}")
        return 2
    out_dir = Path(args.out).resolve() if args.out else gif.parent / "qa"
    try:
        report, code = analyze(gif, out_dir)
    except OSError as exc:
        print(f"erro: GIF ilegível: {exc}")
        return 2

    print(f"quadros: {report['frames']} | duração: {report['duration_ms'] / 1000:.1f}s | "
          f"tamanho: {report['size_bytes'] / 1024:.0f} KB | quadro final parado: {report['final_hold_ms']} ms")
    print(f"prévia 360 px: {out_dir / 'preview-360.png'}")
    print(f"folha de contato: {out_dir / 'contact-sheet.png'}")
    if not report["warnings"]:
        print("sem avisos.")
    for w in report["warnings"]:
        tag = "GRAVE" if w["severe"] else "aviso"
        print(f"{tag}  {w['code']:<16} {w['message']}")
    return code


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    raise SystemExit(main())
