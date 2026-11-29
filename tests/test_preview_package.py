import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import zipfile

from jsonschema import Draft202012Validator

from scripts.package_preview import package


class PreviewPackageTests(unittest.TestCase):
    def test_package_pins_both_repositories(self):
        revision, catalog = "a" * 40, "b" * 40
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            first, second = root / "first.zip", root / "second.zip"
            with patch("scripts.package_preview.subprocess.check_output", return_value=b'{"index_format_version":1,"channel":"preview"}'):
                package(root, revision, catalog, "1.1.0", first)
                package(root, revision, catalog, "1.1.0", second)
            self.assertEqual(first.read_bytes(), second.read_bytes())
            with zipfile.ZipFile(first) as archive:
                self.assertEqual(archive.namelist(), ["addon.json", "responses.json"])
                manifest = json.loads(archive.read("addon.json"))
                schema_path = Path(__file__).resolve().parents[1] / "schemas" / "addon-manifest-v1.schema.json"
                Draft202012Validator(json.loads(schema_path.read_text(encoding="utf-8"))).validate(manifest)
                self.assertEqual(manifest["id"], "allfix.install.universal.preview")
                self.assertEqual(manifest["min_sdk_version"], "1.5.11")
                self.assertEqual(manifest["update"], {
                    "repository": "brad38/GetAll-Addon",
                    "asset_name": "GetAll-Addon-{version}.zip",
                    "include_prereleases": True,
                })
                origin = json.loads(archive.read("responses.json"))["responses"][0]["result"]
                self.assertEqual((origin["ref"], origin["catalog_ref"]), (revision, catalog))

    def test_rejects_mutable_refs_and_public_index(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            output = root / "out.zip"
            with self.assertRaisesRegex(ValueError, "SHAs completos"):
                package(root, "main", "b" * 40, "1.1.0", output)
            with patch("scripts.package_preview.subprocess.check_output", return_value=b'{"index_format_version":1}'):
                with self.assertRaisesRegex(ValueError, "desenvolvimento"):
                    package(root, "a" * 40, "b" * 40, "1.1.0", output)
            self.assertFalse(output.exists())

    def test_official_scope_package_requires_sdk_with_fidelity_gates(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            output=root/"official.zip"
            index=b'{"index_format_version":1,"channel":"preview","execution_policy":"official_upstream_only"}'
            with patch("scripts.package_preview.subprocess.check_output",return_value=index):
                for minimum in ("1.5.11","1.5.69","1.4.99"):
                    with self.subTest(minimum=minimum):
                        with self.assertRaisesRegex(ValueError,"1.5.70"):
                            package(root,"a"*40,"b"*40,"1.5.75",output,minimum)
                        self.assertFalse(output.exists())
                package(root,"a"*40,"b"*40,"1.5.75",output,"1.5.70")
            with zipfile.ZipFile(output) as archive:
                self.assertEqual(json.loads(archive.read("addon.json"))["min_sdk_version"],"1.5.70")

    def test_rejects_noncanonical_versions_before_reading_git_or_creating_zip(self):
        invalid_versions = ("01.1.0", "1.01.0", "1.1.00", "1.2", "1.2.3.4",
                            "1.2.3-beta", "100000000.1.0", "1.2.3\n")
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            output = root / "out.zip"
            for invalid in invalid_versions:
                for version, min_sdk in ((invalid, "1.5.11"), ("1.1.0", invalid)):
                    with self.subTest(version=version, min_sdk=min_sdk):
                        with patch("scripts.package_preview.subprocess.check_output") as git:
                            with self.assertRaisesRegex(ValueError, "sem zeros iniciais"):
                                package(root, "a" * 40, "b" * 40, version, output, min_sdk)
                        git.assert_not_called()
                        self.assertFalse(output.exists())

    def test_version_boundaries_generate_schema_valid_manifests(self):
        schema_path = Path(__file__).resolve().parents[1] / "schemas" / "addon-manifest-v1.schema.json"
        validator = Draft202012Validator(json.loads(schema_path.read_text(encoding="utf-8")))
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for version in ("0.0.0", "99999999.99999999.99999999"):
                with self.subTest(version=version):
                    output = root / (version + ".zip")
                    with patch("scripts.package_preview.subprocess.check_output", return_value=b'{"index_format_version":1,"channel":"preview"}'):
                        package(root, "a" * 40, "b" * 40, version, output, version)
                    with zipfile.ZipFile(output) as archive:
                        validator.validate(json.loads(archive.read("addon.json")))


    def test_update_discovery_preserves_preview_identity_and_recipe_pins(self):
        revision, catalog = "A" * 40, "B" * 40
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            manifests = []
            for version in ("1.5.80", "1.5.81"):
                output = root / f"GetAll-Addon-{version}.zip"
                with patch("scripts.package_preview.subprocess.check_output",
                           return_value=b'{"index_format_version":1,"channel":"preview","execution_policy":"official_upstream_only"}'):
                    package(root, revision, catalog, version, output, "1.5.73")
                with zipfile.ZipFile(output) as archive:
                    self.assertEqual(archive.namelist(), ["addon.json", "responses.json"])
                    manifest = json.loads(archive.read("addon.json"))
                    manifests.append(manifest)
                    self.assertEqual(manifest["version"], version)
                    self.assertEqual(manifest["min_sdk_version"], "1.5.73")
                    self.assertEqual(manifest["entrypoint"], "responses.json")
                    self.assertEqual(manifest["capabilities"], ["installation.recipe.remote"])
                    self.assertEqual(manifest["permissions"], [])
                    self.assertEqual(manifest["update"]["repository"], "brad38/GetAll-Addon")
                    self.assertEqual(
                        manifest["update"]["asset_name"].format(version=version),
                        f"GetAll-Addon-{version}.zip",
                    )
                    self.assertIs(manifest["update"]["include_prereleases"], True)
                    origin = json.loads(archive.read("responses.json"))["responses"][0]["result"]
                    self.assertEqual(origin, {
                        "repository": "brad38/GetAll-Addon", "ref": revision.lower(),
                        "index_path": "index.json", "catalog_ref": catalog.lower(),
                    })
            self.assertEqual(manifests[0]["id"], "allfix.install.universal.preview")
            self.assertEqual(manifests[0]["id"], manifests[1]["id"])
            self.assertEqual(manifests[0]["update"], manifests[1]["update"])

    def test_update_metadata_remains_optional_for_legacy_manifests(self):
        schema = json.loads((Path(__file__).resolve().parents[1] /
                             "schemas/addon-manifest-v1.schema.json").read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema)
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            output = root / "fixture.zip"
            with patch("scripts.package_preview.subprocess.check_output",
                       return_value=b'{"index_format_version":1,"channel":"preview"}'):
                package(root, "a" * 40, "b" * 40, "1.5.81", output, "1.5.73")
            with zipfile.ZipFile(output) as archive:
                manifest = json.loads(archive.read("addon.json"))
            validator.validate(manifest)
            manifest.pop("update")
            validator.validate(manifest)

    def test_update_source_schema_rejects_invalid_metadata(self):
        schema = json.loads((Path(__file__).resolve().parents[1] /
                             "schemas/addon-manifest-v1.schema.json").read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema)
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            output = root / "fixture.zip"
            with patch("scripts.package_preview.subprocess.check_output",
                       return_value=b'{"index_format_version":1,"channel":"preview"}'):
                package(root, "a" * 40, "b" * 40, "1.5.81", output, "1.5.73")
            with zipfile.ZipFile(output) as archive:
                manifest = json.loads(archive.read("addon.json"))
            source = manifest["update"]
            invalid = [
                None, [], {}, {"repository": source["repository"]},
                {"asset_name": source["asset_name"]},
                {**source, "repository": "https://github.com/brad38/GetAll-Addon"},
                {**source, "repository": "../GetAll-Addon"},
                {**source, "asset_name": "../GetAll-Addon-{version}.zip"},
                {**source, "asset_name": "https://example.invalid/addon.zip"},
                {**source, "asset_name": "GetAll-Addon-{tag}.zip"},
                {**source, "asset_name": "GetAll-Addon-{version}.exe"},
                {**source, "asset_name": "a" * 177 + ".zip"},
                {**source, "include_prereleases": "true"},
                {**source, "download_url": "https://example.invalid/addon.zip"},
            ]
            for update in invalid:
                with self.subTest(update=update):
                    self.assertFalse(validator.is_valid({**manifest, "update": update}))
            without_prereleases = {key: value for key, value in source.items()
                                   if key != "include_prereleases"}
            validator.validate({**manifest, "update": without_prereleases})
