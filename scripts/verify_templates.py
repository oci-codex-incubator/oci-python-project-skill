#!/usr/bin/env python3
"""Materialize and verify starters without OCI credentials or cloud operations."""
from __future__ import annotations

import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

SKILL = Path(__file__).resolve().parents[1] / "skills/oci-python-project"
FORMATS = ("cli", "streamlit", "flask", "fastapi-js")


def run(project: Path, *command: str) -> None:
    print(f"> {' '.join(command)}", flush=True)
    subprocess.run(command, cwd=project, check=True, env={**os.environ, "UV_LINK_MODE": "copy"})


def verify(project_format: str, python: str) -> None:
    with tempfile.TemporaryDirectory(prefix=f"oci-python-{project_format}-") as temporary:
        project = Path(temporary) / "project"
        shutil.copytree(SKILL / f"assets/{project_format}-template", project)
        for path in project.rglob("*"):
            if path.is_file():
                path.write_text(path.read_text().replace("__PROJECT_SLUG__", "sample_project")
                                .replace("__PROJECT_NAME__", "sample-project"))
        (project / "src/__PROJECT_SLUG__").rename(project / "src/sample_project")
        (project / "docs/decisions").mkdir(exist_ok=True)
        (project / "scripts").mkdir(exist_ok=True)
        shutil.copy2(SKILL / "scripts/check_project.py", project / "scripts/check_project.py")
        print(f"\nVerifying {project_format} on Python {python}", flush=True)
        run(project, "uv", "lock", "--python", python)
        run(project, "uv", "sync", "--frozen", "--python", python)
        run(project, "uv", "run", "--frozen", "pytest")
        run(project, "uv", "run", "--frozen", "ruff", "check", "src", "tests")
        run(project, "uv", "build")
        run(project, "uv", "run", "--frozen", "python", "scripts/check_project.py", ".")
        # Install only the wheel in a separate environment. This catches broken
        # console entrypoints and missing package data hidden by src-path tests.
        wheel = next((project / "dist").glob("*.whl"))
        isolated = Path(temporary) / "installed"
        run(project, "uv", "venv", "--python", python, str(isolated))
        executable = isolated / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
        run(project, "uv", "pip", "install", "--python", str(executable), str(wheel))
        if project_format == "cli":
            cli = isolated / ("Scripts/sample_project.exe" if os.name == "nt" else "bin/sample_project")
            run(Path(temporary), str(cli), "status")
        elif project_format == "fastapi-js":
            run(Path(temporary), str(executable), "-c",
                "from importlib.resources import files; p=files('sample_project'); "
                "assert (p/'templates/index.html').is_file(); assert (p/'static/app.js').is_file()")
        else:
            run(Path(temporary), str(executable), "-c", "import sample_project.app")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--format", choices=FORMATS)
    parser.add_argument("--python", default="3.12")
    args = parser.parse_args()
    for project_format in (args.format,) if args.format else FORMATS:
        verify(project_format, args.python)
    print("All selected templates passed.")


if __name__ == "__main__":
    main()
