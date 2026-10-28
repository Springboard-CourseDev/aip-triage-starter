"""The setup check behind `triage doctor`.

Each check returns a Check. Required checks decide the exit code. The API key
check only reports whether each variable is set. It never prints a value and
never reads the .env file.
"""

from __future__ import annotations

import json
import os
import sys
from collections.abc import Mapping
from dataclasses import dataclass
from importlib import metadata
from pathlib import Path

from triage import store

REPO_ROOT = Path(__file__).resolve().parent.parent

MIN_PYTHON = (3, 12)
REQUIRED_PACKAGES = ("mcp", "pytest", "mypy")
KEY_VARIABLES = ("GEMINI_API_KEY", "ANTHROPIC_API_KEY", "OPENAI_API_KEY")
MODEL_VARIABLE = "TRIAGE_MODEL"


@dataclass(frozen=True)
class Check:
    name: str
    ok: bool
    detail: str
    required: bool = True


def check_python(version: tuple[int, int] | None = None) -> Check:
    found = version or (sys.version_info.major, sys.version_info.minor)
    wanted = ".".join(str(n) for n in MIN_PYTHON)
    return Check(
        "Python version",
        found >= MIN_PYTHON,
        f"{found[0]}.{found[1]} (needs {wanted} or newer)",
    )


def check_packages() -> Check:
    missing = []
    versions = []
    for name in REQUIRED_PACKAGES:
        try:
            versions.append(f"{name} {metadata.version(name)}")
        except metadata.PackageNotFoundError:
            missing.append(name)
    if missing:
        return Check("Dependencies", False, f"missing: {', '.join(missing)}. Run make setup.")
    return Check("Dependencies", True, ", ".join(versions))


def check_data_files(data_dir: Path | None = None) -> Check:
    folder = data_dir or Path(store.DATA_DIR)
    problems = []
    counts = []
    for name, filename in store.FILES.items():
        path = folder / filename
        try:
            issues = json.loads(path.read_text(encoding="utf-8"))
        except FileNotFoundError:
            problems.append(f"{filename} not found")
            continue
        except json.JSONDecodeError as err:
            problems.append(f"{filename} is not valid JSON ({err.msg}, line {err.lineno})")
            continue
        counts.append(f"{name} {len(issues)}")
    if problems:
        return Check("Data files", False, "; ".join(problems))
    return Check("Data files", True, ", ".join(counts))


def check_api_keys(environ: Mapping[str, str] | None = None) -> Check:
    env: Mapping[str, str] = os.environ if environ is None else environ
    names = (*KEY_VARIABLES, MODEL_VARIABLE)
    parts = [f"{name} {'set' if env.get(name) else 'not set'}" for name in names]
    return Check("API key variables", True, ", ".join(parts), required=False)


def check_env_file(root: Path | None = None) -> Check:
    path = (root or REPO_ROOT) / ".env"
    if path.exists():
        return Check("Practice .env file", True, "present (not read)")
    return Check("Practice .env file", False, "missing. Run make setup to copy .env.example.")


def run_checks() -> list[Check]:
    return [check_python(), check_packages(), check_data_files(), check_api_keys(), check_env_file()]


def format_checks(checks: list[Check]) -> str:
    lines = []
    for check in checks:
        if not check.required:
            status = "info"
        else:
            status = "ok" if check.ok else "FAIL"
        lines.append(f"[{status:<4}] {check.name}: {check.detail}")
    return "\n".join(lines)


def all_required_ok(checks: list[Check]) -> bool:
    return all(check.ok for check in checks if check.required)
