"""Regression gates for the reviewed November 28 catalog additions."""
import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_recipes import validate_recipe_semantics


class CatalogAdditionContractsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.policy = json.loads((ROOT / "scripts/catalog-addition-contracts.json").read_text(encoding="utf-8"))
        cls.entries = json.loads((ROOT / "index.json").read_text(encoding="utf-8"))["recipes"]
        cls.schema = json.loads((ROOT / "schemas/installation-recipe-v9.schema.json").read_text(encoding="utf-8"))

    def test_independent_closed_contracts_match_index_and_schema(self):
        profiles = set()
        for item in self.policy["contracts"]:
            recipe = item["recipe"]
            with self.subTest(project=recipe["project_id"]):
                self.assertNotIn(recipe["build_profile"], profiles)
                profiles.add(recipe["build_profile"])
                entries = [entry for entry in self.entries if entry["project_id"] == recipe["project_id"]
                           and entry["tag"] == recipe["tag"] and entry["status"] != "disabled"]
                self.assertEqual(len(entries), 1)
                entry = entries[0]
                self.assertEqual(json.loads((ROOT / entry["path"]).read_text(encoding="utf-8")), recipe)
                self.assertEqual(entry["game_id"], item["game_id"])
                self.assertEqual(entry["repository"], item["repository"])
                self.assertEqual(sum(branch.get("const") == recipe for branch in self.schema["oneOf"]), 1)
                self.assertEqual(validate_recipe_semantics(recipe, entry, "addition"), [])

    def test_new_profiles_cannot_reach_older_sdk(self):
        for item in self.policy["contracts"]:
            recipe = item["recipe"]
            entry = next(entry for entry in self.entries if entry["project_id"] == recipe["project_id"]
                         and entry["tag"] == recipe["tag"])
            for minimum in ("1.5.72", "1.0.0", "", None, "invalid"):
                with self.subTest(project=recipe["project_id"], minimum=minimum):
                    self.assertTrue(validate_recipe_semantics(recipe, dict(entry, min_sdk_version=minimum), "old-sdk"))

    def test_shared_psp_release_cannot_swap_game_editions(self):
        contracts = {item["recipe"]["project_id"]: item["recipe"] for item in self.policy["contracts"]}
        coo = contracts["gow-psp-recomp-chains-of-olympus"]
        gos = contracts["gow-psp-recomp-ghost-of-sparta"]
        self.assertEqual(coo["source_url"], gos["source_url"])
        self.assertNotEqual(coo["preparation_media"], gos["preparation_media"])
        entry = next(entry for entry in self.entries if entry["project_id"] == coo["project_id"])
        swapped = copy.deepcopy(coo)
        swapped["build_profile"] = gos["build_profile"]
        swapped["preparation_media"] = gos["preparation_media"]
        self.assertTrue(validate_recipe_semantics(swapped, entry, "swapped-psp"))


if __name__ == "__main__":
    unittest.main()
