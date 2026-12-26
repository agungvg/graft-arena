"""Parity + unit tests: Python ArenaBrain vs JS engine must agree exactly."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "services"))
from arena_brain import ArenaBrain  # noqa: E402

CASES = [
    (42, ["py-brain", "node-reflex", "go-shield"], ["cpp-blade", "java-forge", "ruby-charm"]),
    (7, ["cpp-blade", "cpp-blade", "node-reflex"], ["go-shield", "dotnet-core", "php-potion"]),
    (2027, ["py-brain", "java-forge", "dotnet-core"], ["py-brain", "java-forge", "dotnet-core"]),
    (1, ["ruby-charm"], ["php-potion"]),
    (999983, ["go-shield", "go-shield", "go-shield"], ["cpp-blade", "cpp-blade", "cpp-blade"]),
]


class TestArenaBrain(unittest.TestCase):
    def test_catalog_has_8_languages(self):
        langs = {c["language"] for c in ArenaBrain.catalog()}
        self.assertEqual(len(langs), 8)

    def test_polyglot_bonus(self):
        mono = ArenaBrain.bot_stats(["py-brain", "py-brain"])
        poly = ArenaBrain.bot_stats(["py-brain", "node-reflex"])
        self.assertEqual(poly["atk"] - (14 + 10), 2)
        self.assertEqual(mono["atk"], 28)

    def test_battle_deterministic(self):
        r1 = ArenaBrain.battle(*CASES[0])
        r2 = ArenaBrain.battle(*CASES[0])
        self.assertEqual(r1, r2)
        self.assertIn(r1["winner"], ("A", "B"))

    def test_python_js_parity(self):
        js = """
import { battle } from "./web/engine.js";
const cases = %s;
console.log(JSON.stringify(cases.map(([s,a,b]) => {
  const r = battle(s,a,b);
  return {winner:r.winner, rounds:r.rounds, hp_a:r.hpA, hp_b:r.hpB,
          log:r.log.map(e=>e.text)};
})));
""" % json.dumps(CASES)
        out = subprocess.run(["node", "--input-type=module", "-e", js],
                             cwd=ROOT, capture_output=True, text=True, check=True)
        js_results = json.loads(out.stdout)
        for (seed, a, b), jr in zip(CASES, js_results):
            pr = ArenaBrain.battle(seed, a, b)
            self.assertEqual(
                {k: pr[k] for k in ("winner", "rounds", "hp_a", "hp_b", "log")}, jr,
                f"parity mismatch seed={seed}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
