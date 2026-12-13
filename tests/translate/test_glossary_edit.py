import tempfile
import unittest
from pathlib import Path

from easyread.library import glossary
from easyread.library.store import Workspace, write_json_atomic


class GlossaryEditTest(unittest.TestCase):
    def test_updates_named_term_without_modifying_code_math_or_ambiguous_prose(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            ws = Workspace(root)
            text = "hàm lỗi và `hàm lỗi`, $$\\text{hàm lỗi}$$, $\\text{hàm lỗi}$ [1]"
            write_json_atomic(root / "paper.json", {"glossary": [{"en": "Loss Function", "zh": "hàm lỗi"}], "blocks": [
                {"id": "p1", "en": "loss function and `loss function`", "zh": text},
                {"id": "p2", "en": "An unrelated error function", "zh": "hàm lỗi"},
            ]})
            glossary.save(ws, {"en": "loss  function", "zh": "hàm mất mát"})
            glossary.save(ws, {"en": "outlier", "zh": "ngoại lệ"})
            paper = Workspace(root).load("paper")
            self.assertEqual(paper["glossary"], [{"en": "Loss Function", "zh": "hàm mất mát"}, {"en": "outlier", "zh": "ngoại lệ"}])
            self.assertEqual(paper["blocks"][0]["zh"], text.replace("hàm lỗi", "hàm mất mát", 1))
            self.assertEqual(paper["blocks"][1]["zh"], "hàm lỗi")
