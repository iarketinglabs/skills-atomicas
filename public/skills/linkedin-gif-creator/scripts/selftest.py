#!/usr/bin/env python3
"""Autoteste do linkedin-gif-creator.

1. Cada exemplo em assets/examples passa no lint sem erros e, se não for --lint-only,
   renderiza dentro dos limites (tamanho, quadros, quadro final, auditoria de layout).
2. Cada fixture em evals/fixtures dispara o código de erro indicado em "_expect".

Uso:
    python selftest.py [--lint-only] [--out PASTA]

Saída de arquivos vai para PASTA (padrão: pasta temporária do sistema), nunca para a skill.
Código de saída: 0 tudo ok; 1 alguma verificação falhou.
"""
from __future__ import annotations

import argparse
import json
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from gifkit import END_HOLD_MS_MIN, MAX_FRAMES, MAX_GIF_BYTES, SKILL_DIR, load_json  # noqa: E402
from lint_spec import lint  # noqa: E402

EXAMPLES = SKILL_DIR / "assets" / "examples"
FIXTURES = SKILL_DIR / "evals" / "fixtures"


def check_example(path: Path, out_root: Path | None, results: list[tuple[str, bool, str]]) -> None:
    name = f"exemplo {path.stem}"
    spec = load_json(path)
    errors = [f for f in lint(spec, path.parent) if f.level == "erro"]
    if errors:
        results.append((name, False, "lint: " + "; ".join(f"{e.code} {e.message}" for e in errors)))
        return
    if out_root is None:
        results.append((name, True, "lint sem erros (render não executado)"))
        return

    from qa_gif import analyze
    from render_gif import render

    out_dir = out_root / path.stem
    code = render(path, out_dir, force=False)
    if code != 0:
        results.append((name, False, f"render saiu com código {code}"))
        return
    report = json.loads((out_dir / "report.json").read_text(encoding="utf-8"))
    qa, _ = analyze(out_dir / f"{path.stem}.gif", out_dir / "qa")
    problems = []
    if qa["size_bytes"] > MAX_GIF_BYTES:
        problems.append(f"tamanho {qa['size_bytes']} bytes")
    if qa["frames"] > MAX_FRAMES:
        problems.append(f"{qa['frames']} quadros")
    if qa["final_hold_ms"] < END_HOLD_MS_MIN:
        problems.append(f"quadro final {qa['final_hold_ms']} ms")
    for scene in report["scenes"]:
        if scene["issues"]:
            problems.append(f"cena {scene['index'] + 1}: {scene['issues'][0]}")
    if qa["severe"]:
        problems.append("QA com aviso grave: " + ", ".join(w["code"] for w in qa["warnings"] if w["severe"]))
    detail = f"{qa['frames']} quadros, {qa['duration_ms'] / 1000:.1f}s, {qa['size_bytes'] / 1024:.0f} KB, quadro final {qa['final_hold_ms']} ms"
    results.append((name, not problems, detail if not problems else "; ".join(problems)))


def check_fixture(path: Path, results: list[tuple[str, bool, str]]) -> None:
    name = f"fixture {path.stem}"
    spec = load_json(path)
    expect = spec.get("_expect")
    caption = spec.get("_caption")
    found = lint(spec, path.parent, caption)
    codes = {f.code for f in found if f.level == "erro"}
    if expect in codes:
        results.append((name, True, f"lint detectou {expect}"))
    else:
        results.append((name, False, f"esperado {expect}; encontrado {sorted(codes) or 'nenhum erro'}"))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Autoteste do linkedin-gif-creator.")
    parser.add_argument("--lint-only", action="store_true", help="não renderiza, só valida o lint")
    parser.add_argument("--out", help="pasta para os GIFs de teste")
    args = parser.parse_args(argv)

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    results: list[tuple[str, bool, str]] = []
    out_root: Path | None = None
    if not args.lint_only:
        out_root = Path(args.out) if args.out else Path(tempfile.mkdtemp(prefix="linkedin-gif-selftest-"))
        out_root.mkdir(parents=True, exist_ok=True)

    for path in sorted(EXAMPLES.glob("*.json")):
        check_example(path, out_root, results)
    for path in sorted(FIXTURES.glob("bad-*.json")):
        check_fixture(path, results)

    failed = 0
    for name, ok, detail in results:
        failed += 0 if ok else 1
        print(f"{'OK  ' if ok else 'FALHA'}  {name:<32} {detail}")
    print(f"\n{len(results) - failed}/{len(results)} verificações ok")
    if out_root:
        print(f"saídas de teste: {out_root}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
