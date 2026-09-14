#!/usr/bin/env python3
"""Check the OCI Python Project Standard completion contract.

This intentionally uses only the Python standard library so organizations can copy it
into repositories before their dependency environment is available.
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path


COMMON_PATHS = (
    ".gitignore",
    ".oci-project.yml",
    "AGENTS.md",
    "README.md",
    "pyproject.toml",
    "docs/architecture.md",
    "docs/requirements.md",
    "docs/decisions",
    "src",
    "tests",
    "uv.lock",
)


def manifest_value(manifest: str, key: str) -> str | None:
    match = re.search(rf"^{re.escape(key)}:\s*([^#\n]+)", manifest, re.MULTILINE)
    return match.group(1).strip().strip("'\"") if match else None


def check(root: Path) -> list[str]:
    errors = [f"missing required path: {path}" for path in COMMON_PATHS if not (root / path).exists()]
    manifest_path = root / ".oci-project.yml"
    if not manifest_path.exists():
        return errors

    manifest = manifest_path.read_text(encoding="utf-8")
    if manifest_value(manifest, "standard_version") != "1":
        errors.append(".oci-project.yml must set standard_version: 1")
    project_format = manifest_value(manifest, "format")
    valid_formats = {"cli", "streamlit", "flask", "fastapi-js"}
    if project_format not in valid_formats:
        errors.append(".oci-project.yml format must be cli, streamlit, flask, or fastapi-js")
        return errors
    if not manifest_value(manifest, "python"):
        errors.append(".oci-project.yml must declare python")
    if "oci_services:" not in manifest:
        errors.append(".oci-project.yml must declare oci_services")
    if "deployment:" not in manifest:
        errors.append(".oci-project.yml must declare deployment")
    if "exceptions:" not in manifest:
        errors.append(".oci-project.yml must declare exceptions")

    packages = [path for path in (root / "src").iterdir()] if (root / "src").is_dir() else []
    packages = [path for path in packages if path.is_dir() and (path / "__init__.py").is_file()]
    if not packages:
        errors.append("src must contain an importable package with __init__.py")
        return errors
    entrypoint = "cli.py" if project_format == "cli" else "app.py"
    if not any((package / entrypoint).is_file() for package in packages):
        errors.append(f"{project_format} projects need {entrypoint} in an importable src package")
    pyproject = (root / "pyproject.toml").read_text(encoding="utf-8") if (root / "pyproject.toml").exists() else ""
    if "requires-python" not in pyproject:
        errors.append("pyproject.toml must declare requires-python")
    if project_format == "cli" and "[project.scripts]" not in pyproject:
        errors.append("CLI projects must expose a [project.scripts] entry point")
    if project_format == "fastapi-js" and not any((package / "static").is_dir() for package in packages):
        errors.append("fastapi-js projects need a static directory in an importable src package")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Check an OCI Python project against the organization contract.")
    parser.add_argument("root", nargs="?", default=".", help="project root (default: current directory)")
    root = Path(parser.parse_args().root).resolve()
    errors = check(root)
    if errors:
        print("OCI project standard check failed:")
        print("\n".join(f"- {error}" for error in errors))
        return 1
    print(f"OCI project standard check passed: {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
