import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "tools" / "prepare_scene_manifest.py"
SPEC = importlib.util.spec_from_file_location("prepare_scene_manifest", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class SceneManifestTests(unittest.TestCase):
    def test_public_scenario_has_nine_contiguous_scenes(self):
        result = MODULE.extract(ROOT / "demo" / "scenario_v3.md")
        self.assertEqual(len(result["scenes"]), 9)
        self.assertEqual(result["target_duration_seconds"], 170)
        self.assertEqual(result["scenes"][0]["start_seconds"], 0)
        self.assertEqual(result["scenes"][-1]["end_seconds"], 170)
        for left, right in zip(result["scenes"], result["scenes"][1:]):
            self.assertEqual(left["end_seconds"], right["start_seconds"])
        self.assertFalse(result["audio_generated"])
        self.assertFalse(result["video_generated"])

    def test_rejects_non_contiguous_or_incomplete_scenario(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "broken.md"
            path.write_text("### S01｜0:00–0:15　Only one\n\n**ナレーション**\n\nText\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                MODULE.extract(path)


if __name__ == "__main__":
    unittest.main()
