#!/usr/bin/env python3
"""Validate the shape and basic semantics of a JSON or JSONL RAG eval dataset."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


BEHAVIORS = {"answer", "abstain", "clarify", "escalate"}
REQUIRED_LIST_FIELDS = ("source_ids", "required_evidence", "must_not", "risk_tags")


def load_cases(path: Path) -> list[Any]:
    text = path.read_text(encoding="utf-8-sig")
    try:
        value = json.loads(text)
    except json.JSONDecodeError:
        value = []
        for line_number, line in enumerate(text.splitlines(), start=1):
            if not line.strip():
                continue
            try:
                value.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise ValueError(f"line {line_number}: invalid JSON: {exc.msg}") from exc
    if isinstance(value, dict):
        return [value]
    if not isinstance(value, list):
        raise ValueError("dataset root must be a case object, array, or JSONL records")
    return value


def validate_case(case: Any, index: int) -> list[str]:
    prefix = f"case[{index}]"
    if not isinstance(case, dict):
        return [f"{prefix}: expected an object"]

    errors: list[str] = []
    for field in ("case_id", "query"):
        if not isinstance(case.get(field), str) or not case[field].strip():
            errors.append(f"{prefix}: {field} must be a non-empty string")

    behavior = case.get("expected_behavior")
    if not isinstance(behavior, str) or behavior not in BEHAVIORS:
        errors.append(f"{prefix}: expected_behavior must be one of {sorted(BEHAVIORS)}")

    for field in REQUIRED_LIST_FIELDS:
        values = case.get(field)
        if not isinstance(values, list) or any(not isinstance(item, str) or not item.strip() for item in values):
            errors.append(f"{prefix}: {field} must be an array of non-empty strings")

    if behavior == "answer" and isinstance(case.get("required_evidence"), list) and not case["required_evidence"]:
        errors.append(f"{prefix}: answer cases require at least one required_evidence item")
    if "audience" in case and (
        not isinstance(case["audience"], list)
        or any(not isinstance(item, str) or not item.strip() for item in case["audience"])
    ):
        errors.append(f"{prefix}: audience must be an array of non-empty strings")
    if "reference_answer" in case and not isinstance(case["reference_answer"], str):
        errors.append(f"{prefix}: reference_answer must be a string when supplied")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", type=Path, help="JSON array/object or JSONL file")
    args = parser.parse_args()

    try:
        cases = load_cases(args.dataset)
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"invalid dataset: {exc}", file=sys.stderr)
        return 2
    if not cases:
        print("invalid dataset: no cases found", file=sys.stderr)
        return 2

    errors: list[str] = []
    seen: set[str] = set()
    for index, case in enumerate(cases, start=1):
        errors.extend(validate_case(case, index))
        if isinstance(case, dict):
            case_id = case.get("case_id")
            if isinstance(case_id, str) and case_id:
                if case_id in seen:
                    errors.append(f"case[{index}]: duplicate case_id {case_id!r}")
                seen.add(case_id)

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"valid dataset: {len(cases)} case(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
