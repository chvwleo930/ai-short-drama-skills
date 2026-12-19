import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import validate_shots  # noqa: E402


class ShotValidatorTests(unittest.TestCase):
    def test_sample_manifest_passes(self):
        data = json.loads((ROOT / "examples" / "sample-shots.json").read_text(encoding="utf-8"))
        self.assertEqual(validate_shots.validate_manifest(data), [])

    def test_dialogue_requires_audio_ref(self):
        bad = {
            "project": "demo",
            "episode": "EP01",
            "shots": [
                {
                    "shot_id": "S1",
                    "scene_id": "SC1",
                    "duration_sec": 4,
                    "camera": "CU",
                    "action": "Speaks",
                    "characters": ["a"],
                    "dialogue": "Hello",
                    "status": "draft",
                }
            ],
        }
        errors = validate_shots.validate_manifest(bad)
        self.assertTrue(any("audio_ref" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
