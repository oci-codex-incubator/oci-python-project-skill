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
    "run/.env.example",
    "run/README.md",
    "run/local.sh",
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
    deployment = manifest_value(manifest, "deployment")
    if deployment not in {"local", "container", "function", "oci-devops"}:
        errors.append(".oci-project.yml deployment must be local, container, function, or oci-devops")
    if deployment == "container":
        container_paths = (
            "Dockerfile",
            ".dockerignore",
            "run/build-push-image.sh",
            "run/deploy-container-instance.sh",
        )
        errors.extend(
            f"container deployments need {path}" for path in container_paths if not (root / path).is_file()
        )
        if (root / "run/container.env.example").exists():
            errors.append("container deployments must use only run/.env.example for configuration")
        for path in container_paths[-2:]:
            script_path = root / path
            if script_path.is_file():
                script = script_path.read_text(encoding="utf-8")
                if "RUN_ENV_FILE" not in script or ".env" not in script:
                    errors.append(f"{path} must load run/.env and support RUN_ENV_FILE")
    if "exceptions:" not in manifest:
        errors.append(".oci-project.yml must declare exceptions")

    env_example_path = root / "run/.env.example"
    if env_example_path.is_file():
        env_example = env_example_path.read_text(encoding="utf-8")
        for section in ("Required", "Local", "Container"):
            if f"# {section}" not in env_example:
                errors.append(f"run/.env.example must document a {section!r} section")
    local_runner_path = root / "run/local.sh"
    if local_runner_path.is_file():
        local_runner = local_runner_path.read_text(encoding="utf-8")
        if "set -eu" not in local_runner:
            errors.append("run/local.sh must enable strict shell mode with 'set -eu'")
        if "RUN_ENV_FILE" not in local_runner or "PROJECT_RUN_COMMAND" not in local_runner:
            errors.append("run/local.sh must load a named environment file and validate PROJECT_RUN_COMMAND")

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
