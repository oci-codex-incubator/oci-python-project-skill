"""Regression tests for the dependency-free project-standard checker."""

from __future__ import annotations

import importlib.util
import shutil
import tempfile
import unittest
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
CHECKER_PATH = REPOSITORY_ROOT / "scripts" / "check_project.py"
CLI_TEMPLATE = REPOSITORY_ROOT / "skills" / "oci-python-project" / "assets" / "cli-template"

spec = importlib.util.spec_from_file_location("check_project", CHECKER_PATH)
assert spec and spec.loader
check_project = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check_project)


class ProjectContractTests(unittest.TestCase):
    def make_project(self) -> Path:
        temporary_directory = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, temporary_directory)
        project = temporary_directory / "project"
        shutil.copytree(CLI_TEMPLATE, project)
        for path in project.rglob("*"):
            if path.is_file():
                path.write_text(
                    path.read_text(encoding="utf-8")
                    .replace("__PROJECT_SLUG__", "sample_project")
                    .replace("__PROJECT_NAME__", "sample-project"),
                    encoding="utf-8",
                )
        (project / "docs" / "decisions").mkdir(exist_ok=True)
        (project / "uv.lock").touch()
        return project

    def test_local_template_satisfies_the_contract(self) -> None:
        self.assertEqual(check_project.check(self.make_project()), [])

    def test_container_deployment_requires_container_artifacts(self) -> None:
        project = self.make_project()
        manifest = project / ".oci-project.yml"
        manifest.write_text(manifest.read_text(encoding="utf-8").replace("deployment: local", "deployment: container"))
        errors = check_project.check(project)
        self.assertIn("container deployments need Dockerfile", errors)
        self.assertIn("container deployments need run/build-push-image.sh", errors)
        self.assertIn("container deployments need run/deploy-container-instance.sh", errors)

    def test_invalid_deployment_is_reported(self) -> None:
        project = self.make_project()
        manifest = project / ".oci-project.yml"
        manifest.write_text(manifest.read_text(encoding="utf-8").replace("deployment: local", "deployment: magic"))
        self.assertIn(".oci-project.yml deployment must be local, container, function, or oci-devops", check_project.check(project))

    def test_missing_environment_documentation_is_reported(self) -> None:
        project = self.make_project()
        environment = project / "run" / ".env.example"
        environment.write_text("export PROJECT_RUN_COMMAND='uv run sample_project --help'\n", encoding="utf-8")
        self.assertIn("run/.env.example must document a 'Required' section", check_project.check(project))

    def test_container_uses_one_environment_file(self) -> None:
        project = self.make_project()
        manifest = project / ".oci-project.yml"
        manifest.write_text(manifest.read_text(encoding="utf-8").replace("deployment: local", "deployment: container"))
        (project / "run" / "container.env.example").write_text("", encoding="utf-8")
        self.assertIn("container deployments must use only run/.env.example for configuration", check_project.check(project))
