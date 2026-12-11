#!/usr/bin/env python3
"""QA estrutural e folhas paginadas com todos os frames do GIF em ordem."""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

MAX_BYTES = 5 * 1024 * 1024
MAX_FRAMES = 250
MIN_FINAL_HOLD_MS = 2500
SHEET_FRAMES = 48
SHEET_COLS = 4
THUMB_W = 260
ALLOWED_SIZES = {(1080, 1350), (1080, 1080)}


def main(argv: list[str] | None = None) -> int:
    from PIL import Image, ImageDraw, ImageFont, ImageSequence, ImageStat

    args = argv if argv is not None else sys.argv[1:]
    if not args:
        print("uso: python scripts/qa_gif.py arquivo.gif [--out PASTA]")
        return 2
    gif = Path(args[0]).resolve()
    out_dir = Path(args[2]).resolve() if len(args) > 2 and args[1] == "--out" else gif.parent / "qa"
    if not gif.is_file():
        print(f"erro: GIF não encontrado: {gif}")
        return 2

    try:
        im = Image.open(gif)
        frames, durations = [], []
        for frame in ImageSequence.Iterator(im):
            frames.append(frame.convert("RGB").copy())
            durations.append(int(frame.info.get("duration", 100)))
    except OSError as exc:
        print(f"erro: GIF ilegível: {exc}")
        return 2
    if not frames:
        print("erro: GIF sem frames")
        return 2

    size_bytes = gif.stat().st_size
    width, height = frames[0].size
    total_ms = sum(durations)
    final_hash = hashlib.blake2b(frames[-1].tobytes(), digest_size=16).digest()
    final_hold_ms = 0
    for frame, duration in zip(reversed(frames), reversed(durations)):
        if hashlib.blake2b(frame.tobytes(), digest_size=16).digest() != final_hash:
            break
        final_hold_ms += duration

    warnings: list[dict] = []
    severe = False

    def warn(code: str, message: str, is_severe: bool = False) -> None:
        nonlocal severe
        warnings.append({"code": code, "message": message, "severe": is_severe})
        severe = severe or is_severe

    if size_bytes > MAX_BYTES:
        warn("W_SIZE", f"{size_bytes / 1024 / 1024:.1f} MB acima do limite local de 5 MB", True)
    if len(frames) > MAX_FRAMES:
        warn("W_FRAMES", f"{len(frames)} frames acima do limite local de {MAX_FRAMES}", True)
    if (width, height) not in ALLOWED_SIZES:
        warn("W_DIMENSIONS", f"dimensão {width}x{height} fora das dimensões suportadas pelo renderer")
    if final_hold_ms < MIN_FINAL_HOLD_MS:
        warn("W_FINAL_HOLD", f"último estado permanece {final_hold_ms} ms; referência local {MIN_FINAL_HOLD_MS} ms")
    if im.info.get("loop") is None:
        warn("W_LOOP", "arquivo sem indicador de loop; confirme no visualizador ou no LinkedIn")
    if ImageStat.Stat(frames[0].convert("L")).stddev[0] < 3:
        warn("W_FIRST_FRAME", "primeiro frame tem pouca variação visual; confira se orienta a mensagem")

    out_dir.mkdir(parents=True, exist_ok=True)
    for name, image in (("preview-360.png", frames[0]), ("preview-final-360.png", frames[-1])):
        image.resize((360, round(image.height * 360 / image.width)), Image.Resampling.LANCZOS).save(out_dir / name)

    try:
        font = ImageFont.truetype("arial.ttf", 14)
    except OSError:
        font = ImageFont.load_default()
    thumb_h = round(height * THUMB_W / width)
    label_h = 28
    elapsed_by_frame = []
    elapsed = 0
    for duration in durations:
        elapsed_by_frame.append(elapsed)
        elapsed += duration

    contact_sheets = []
    page_count = (len(frames) + SHEET_FRAMES - 1) // SHEET_FRAMES
    for page_index in range(page_count):
        start = page_index * SHEET_FRAMES
        end = min(start + SHEET_FRAMES, len(frames))
        rows = (end - start + SHEET_COLS - 1) // SHEET_COLS
        sheet = Image.new(
            "RGB",
            (SHEET_COLS * (THUMB_W + 12) + 12, rows * (thumb_h + label_h + 10) + 12),
            (232, 235, 239),
        )
        draw = ImageDraw.Draw(sheet)
        for local_index, frame_index in enumerate(range(start, end)):
            x = 12 + (local_index % SHEET_COLS) * (THUMB_W + 12)
            y = 12 + (local_index // SHEET_COLS) * (thumb_h + label_h + 10)
            sheet.paste(frames[frame_index].resize((THUMB_W, thumb_h), Image.Resampling.LANCZOS), (x, y))
            start_ms = elapsed_by_frame[frame_index]
            end_ms = start_ms + durations[frame_index]
            draw.text((x, y + thumb_h + 4), f"f{frame_index + 1} · {start_ms}–{end_ms} ms", fill=(30, 40, 52), font=font)
        name = "contact-sheet.png" if page_index == 0 else f"contact-sheet-{page_index + 1:03d}.png"
        sheet.save(out_dir / name)
        contact_sheets.append({
            "path": str(out_dir / name),
            "first_frame": start + 1,
            "last_frame": end,
            "frame_count": end - start,
            "start_ms": elapsed_by_frame[start],
            "end_ms": elapsed_by_frame[end - 1] + durations[end - 1],
        })

    unique_adjacent = 0
    previous = None
    for frame in frames:
        digest = hashlib.blake2b(frame.tobytes(), digest_size=16).digest()
        if digest != previous:
            unique_adjacent += 1
            previous = digest
    report = {
        "gif": str(gif),
        "dimensions": [width, height],
        "frames_total": len(frames),
        "frames_unique_adjacent": unique_adjacent,
        "duration_ms": total_ms,
        "final_hold_ms": final_hold_ms,
        "size_bytes": size_bytes,
        "preview_first": str(out_dir / "preview-360.png"),
        "preview_final": str(out_dir / "preview-final-360.png"),
        "contact_sheets": contact_sheets,
        "text_count_note": "Este QA não executa OCR. Em GIF existente, use OCR como estimativa, confira cada estado no frame e conte caracteres após normalizar espaços.",
        "warnings": warnings,
        "severe": severe,
    }
    (out_dir / "qa-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"frames: {len(frames)} ({unique_adjacent} mudanças visuais adjacentes) | duração: {total_ms / 1000:.1f}s | estado final: {final_hold_ms}ms | tamanho: {size_bytes // 1024} KB")
    print(f"prévia inicial 360 px: {out_dir / 'preview-360.png'}")
    print(f"prévia final 360 px: {out_dir / 'preview-final-360.png'}")
    print(f"folhas em sequência: {len(contact_sheets)}; cobertura completa f1–f{len(frames)}")
    for sheet in contact_sheets:
        print(f"  {sheet['path']} — f{sheet['first_frame']}–f{sheet['last_frame']}")
    for item in warnings:
        print(f"{'GRAVE' if item['severe'] else 'aviso'} {item['code']}: {item['message']}")
    if not warnings:
        print("sem avisos.")
    return 1 if severe else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())