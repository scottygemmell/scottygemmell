import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

SOURCE = Path(__file__).resolve().parents[1]


class NegativeControlTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = Path(tempfile.mkdtemp(prefix="v6-negative-"))
        cls.pristine = cls.root / "pristine"
        shutil.copytree(
            SOURCE,
            cls.pristine,
            ignore=shutil.ignore_patterns(".git", "__pycache__", ".venv", "node_modules"),
        )

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.root, ignore_errors=True)

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(dir=self.root))
        shutil.copytree(self.pristine, self.tmp, dirs_exist_ok=True)

    def run_script(self, name, *args):
        return subprocess.run(
            [sys.executable, f"scripts/{name}", *args],
            cwd=self.tmp,
            env={**os.environ, "PROFILE_ROOT": str(self.tmp)},
            capture_output=True,
            text=True,
        )

    def mutate_yaml(self, name, mutate):
        path = self.tmp / "data" / name
        data = yaml.safe_load(path.read_text())
        mutate(data)
        path.write_text(yaml.safe_dump(data, sort_keys=False))

    def test_duplicate_achievement_id_is_rejected(self):
        self.mutate_yaml("achievements.yaml", lambda data: data["achievements"].append(dict(data["achievements"][0])))
        self.assertNotEqual(self.run_script("validate_registry.py").returncode, 0)

    def test_unapproved_achievement_is_rejected(self):
        self.mutate_yaml("achievements.yaml", lambda data: data["achievements"][0].__setitem__("publication_status", "draft"))
        self.assertNotEqual(self.run_script("validate_registry.py").returncode, 0)

    def test_duplicate_source_id_is_rejected(self):
        self.mutate_yaml("sources.yaml", lambda data: data["sources"].append(dict(data["sources"][0])))
        self.assertNotEqual(self.run_script("validate_registry.py").returncode, 0)

    def test_approval_without_verified_source_is_rejected(self):
        def mutate(data):
            data["achievements"][0]["evidence"] = [{"source_id": "SRC-002", "classification": "independently_documented"}]
        self.mutate_yaml("achievements.yaml", mutate)
        self.assertNotEqual(self.run_script("validate_registry.py").returncode, 0)

    def test_unapproved_portfolio_file_is_rejected(self):
        (self.tmp / "portfolio" / "secret-draft.md").write_text("# Secret draft\n\nStatus: draft for review.\n")
        self.assertNotEqual(self.run_script("validate_registry.py").returncode, 0)

    def test_broken_internal_link_is_rejected(self):
        readme = self.tmp / "README.md"
        readme.write_text(readme.read_text() + "\n[Missing](portfolio/missing.md)\n")
        self.assertNotEqual(self.run_script("validate_registry.py").returncode, 0)

    def test_invalid_brand_colour_is_rejected(self):
        self.mutate_yaml("brand-tokens.yaml", lambda data: data["personal"].__setitem__("graphite", "not-a-colour"))
        self.assertNotEqual(self.run_script("validate_registry.py").returncode, 0)

    def test_low_contrast_light_heading_is_rejected(self):
        path = self.tmp / "assets" / "architecture" / "compact-light.svg"
        path.write_text(path.read_text().replace("#1C4A0A", "#8DD94D"))
        self.assertNotEqual(self.run_script("validate_registry.py").returncode, 0)

    def test_modified_generated_readme_is_rejected(self):
        readme = self.tmp / "README.md"
        readme.write_text(readme.read_text() + "\nmanual edit\n")
        self.assertNotEqual(self.run_script("build_readme.py", "--check").returncode, 0)

    def test_unknown_atlas_relationship_is_rejected(self):
        def mutate(data):
            data["nodes"][0]["relationships"][0]["target"] = "missing.node"
        self.mutate_yaml("atlas.yaml", mutate)
        self.assertNotEqual(self.run_script("build_atlas.py", "--check").returncode, 0)

    def test_manifest_without_execution_is_rejected(self):
        (self.tmp / "release-manifest.json").write_text(json.dumps({
            "manifest_version": 3,
            "release": "v7-demonstrated-authority",
            "baseline_commit": "0b02e2dd9df98056d63d64208585ef0222ad7d33",
            "content_commit": None,
            "branch": "test",
            "generated_at": "2026-12-05T00:00:00+00:00",
            "ci_run_id": None,
            "environment": {},
            "validation": {"status": "passed", "commands": []},
            "unresolved": [],
            "files": {},
        }))
        self.assertNotEqual(self.run_script("verify_release_manifest.py").returncode, 0)

    def test_unlisted_root_file_is_rejected(self):
        (self.tmp / "notes.md").write_text("# Notes\n")
        self.assertNotEqual(self.run_script("validate_registry.py").returncode, 0)

    def test_unlisted_file_outside_portfolio_is_rejected(self):
        (self.tmp / "docs" / "secret.md").write_text("# Secret\n")
        self.assertNotEqual(self.run_script("validate_registry.py").returncode, 0)

    def test_evidence_classification_mismatch_is_rejected(self):
        def mutate(data):
            data["achievements"][0]["evidence"][0]["classification"] = "engineering_verified"
        self.mutate_yaml("achievements.yaml", mutate)
        self.assertNotEqual(self.run_script("validate_registry.py").returncode, 0)

    def test_missing_applicability_is_rejected(self):
        def mutate(data):
            del data["achievements"][0]["evidence"][0]["applicability"]
        self.mutate_yaml("achievements.yaml", mutate)
        self.assertNotEqual(self.run_script("validate_registry.py").returncode, 0)

    def test_claim_type_without_supporting_evidence_is_rejected(self):
        def mutate(data):
            data["achievements"][1]["claim_type"] = "manufacturing_agreement"
        self.mutate_yaml("achievements.yaml", mutate)
        self.assertNotEqual(self.run_script("validate_registry.py").returncode, 0)

    def test_unknown_atlas_relationship_is_rejected_by_registry(self):
        path = self.tmp / "atlas" / "atlas-data.js"
        data = json.loads(path.read_text().removeprefix("window.ATLAS_DATA = ").rstrip(";\n"))
        data["nodes"][0]["relationships"][0]["target"] = "missing.node"
        path.write_text("window.ATLAS_DATA = " + json.dumps(data, indent=2, ensure_ascii=False) + ";\n")
        self.assertNotEqual(self.run_script("validate_registry.py").returncode, 0)

    def test_unknown_hotspot_node_is_rejected(self):
        path = self.tmp / "atlas" / "index.html"
        html = path.read_text()
        path.write_text(html.replace('data-node="bm.perception"', 'data-node="missing.node"', 1))
        self.assertNotEqual(self.run_script("validate_registry.py").returncode, 0)

    def test_manifest_with_unexpected_extra_file_is_rejected(self):
        (self.tmp / "extra-note.txt").write_text("extra\n")
        result = self.run_script("verify_release_manifest.py")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("unlisted in manifest", result.stdout + result.stderr)

    def test_manifest_missing_file_is_rejected(self):
        path = self.tmp / "release-manifest.json"
        manifest = json.loads(path.read_text())
        manifest["files"].pop("README.md", None)
        path.write_text(json.dumps(manifest, indent=2))
        result = self.run_script("verify_release_manifest.py")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("unlisted in manifest", result.stdout + result.stderr)

    def test_current_manifest_verifies(self):
        result = self.run_script("verify_release_manifest.py")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_chronology_unknown_evidence_is_rejected(self):
        def mutate(data):
            data["milestones"][0]["evidence"] = ["SRC-999"]
        self.mutate_yaml("chronology.yaml", mutate)
        self.assertNotEqual(self.run_script("validate_registry.py").returncode, 0)

    def test_chronology_classification_mismatch_is_rejected(self):
        def mutate(data):
            data["milestones"][0]["classification"] = "independently_documented"
        self.mutate_yaml("chronology.yaml", mutate)
        self.assertNotEqual(self.run_script("validate_registry.py").returncode, 0)

    def test_modified_chronology_asset_is_rejected(self):
        path = self.tmp / "assets" / "architecture" / "chronology-light.svg"
        path.write_text(path.read_text().replace("</svg>", "<!-- edited --></svg>"))
        self.assertNotEqual(self.run_script("build_chronology.py", "--check").returncode, 0)

    def test_low_contrast_chronology_is_rejected(self):
        path = self.tmp / "assets" / "architecture" / "chronology-light.svg"
        path.write_text(path.read_text().replace("#1C4A0A", "#8DD94D"))
        self.assertNotEqual(self.run_script("validate_registry.py").returncode, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
