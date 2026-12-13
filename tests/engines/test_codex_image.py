import threading
import unittest

from easyread.engines import codex_image, engines


class CodexImageTest(unittest.TestCase):
    def test_locked_provider_has_no_image_generation(self):
        with self.assertRaises(engines.EngineError):
            codex_image.edit({}, b"", "image", threading.Event())

    def test_cancelled_request(self):
        cancel = threading.Event()
        cancel.set()
        with self.assertRaises(engines.Cancelled):
            codex_image.edit({}, b"", "image", cancel)
