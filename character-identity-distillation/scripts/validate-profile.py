#!/usr/bin/env python3
"""validate-profile.py — sanity-check a profile.yaml against schema.yaml.

Usage:
    python scripts/validate-profile.py <character-skill-dir>

Example:
    python scripts/validate-profile.py \
        {HERMES_HOME}/skills/identity/example-project-identity

Exit code:
    0 — all checks pass
    1 — schema missing
    2 — required field missing
    3 — type mismatch
    4 — range violation
    5 — invariant violation
"""
from __future__ import annotations

import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("PyYAML not installed. Run: pip install pyyaml", file=sys.stderr)
    sys.exit(1)


def _resolve(dotted: str, root):
    """Walk a dotted path like 'baseline.height_cm' through nested dicts."""
    cur = root
    for part in dotted.split("."):
        if isinstance(cur, dict) and part in cur:
            cur = cur[part]
        else:
            return None
    return cur


def _is_empty(value) -> bool:
    if value is None:
        return True
    if isinstance(value, str) and not value.strip():
        return True
    if isinstance(value, (list, dict)) and len(value) == 0:
        return True
    return False


def validate(skill_dir: Path) -> int:
    profile_path = skill_dir / "profile.yaml"
    schema_path = skill_dir / "schema.yaml"

    if not profile_path.exists():
        print(f"ERROR: {profile_path} not found", file=sys.stderr)
        return 1
    if not schema_path.exists():
        print(f"ERROR: {schema_path} not found", file=sys.stderr)
        return 1

    profile = yaml.safe_load(profile_path.read_text(encoding="utf-8"))
    schema = yaml.safe_load(schema_path.read_text(encoding="utf-8"))

    errors: list[str] = []

    # 1. Required fields present and non-empty
    for field in schema.get("required", []):
        value = _resolve(field, profile)
        if _is_empty(value):
            errors.append(f"required field missing or empty: {field}")

    # 2. Type checks
    for field, expected in schema.get("types", {}).items():
        value = _resolve(field, profile)
        if value is None:
            continue  # missing is a required-field issue, not a type issue
        if expected == "number" and not isinstance(value, (int, float)):
            errors.append(f"type mismatch: {field} should be number, got {type(value).__name__}")
        elif expected == "string" and not isinstance(value, str):
            errors.append(f"type mismatch: {field} should be string, got {type(value).__name__}")
        elif expected == "boolean" and not isinstance(value, bool):
            errors.append(f"type mismatch: {field} should be boolean, got {type(value).__name__}")
        elif expected == "array" and not isinstance(value, list):
            errors.append(f"type mismatch: {field} should be array, got {type(value).__name__}")
        elif expected == "object" and not isinstance(value, dict):
            errors.append(f"type mismatch: {field} should be object, got {type(value).__name__}")

    # 3. Range checks
    for field, (lo, hi) in schema.get("ranges", {}).items():
        value = _resolve(field, profile)
        if isinstance(value, (int, float)) and not (lo <= value <= hi):
            errors.append(f"range violation: {field}={value} not in [{lo}, {hi}]")

    # 4. Invariants
    for inv in schema.get("invariants", []):
        # Very small DSL — extend as needed
        if inv == "markers.length >= 1":
            markers = _resolve("markers", profile) or []
            if len(markers) < 1:
                errors.append("invariant: at least one marker required")
        elif inv == "default_outfit.jewelry.length >= 1":
            jewelry = _resolve("default_outfit.jewelry", profile) or []
            if len(jewelry) < 1:
                errors.append("invariant: at least one jewelry item required")
        elif inv == "all status in ['draft', 'locked']":
            status = _resolve("status", profile)
            if status not in ("draft", "locked"):
                errors.append(f"invariant: status '{status}' not in ['draft', 'locked']")
        elif inv == "frozen_at is not null if status == 'locked'":
            status = _resolve("status", profile)
            frozen = _resolve("frozen_at", profile)
            if status == "locked" and frozen is None:
                errors.append("invariant: frozen_at must be set when status is locked")

    # Report
    if errors:
        print(f"FAIL: {len(errors)} issue(s) in {profile_path}", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 2 if any("required field" in e or "invariant" in e for e in errors) else 3

    print(f"OK: {profile_path} validates against {schema_path}")
    return 0


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        return 1
    skill_dir = Path(sys.argv[1]).expanduser().resolve()
    if not skill_dir.is_dir():
        print(f"ERROR: {skill_dir} is not a directory", file=sys.stderr)
        return 1
    return validate(skill_dir)


if __name__ == "__main__":
    sys.exit(main())
