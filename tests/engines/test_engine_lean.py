"""翻译时本机 CLI 只带用得到的东西：Claude 只给 Read 工具，Codex 关掉用户的 MCP 和用不到的功能；不认新参数时退回原样。
python -m unittest tests.engines.test_engine_lean"""
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from easyread.engines import engines

def fake_popen(calls, replies):
    """记下每次的命令行，按顺序返回 replies 里的 (stdout, 'stderr' 或 None)。"""
    def popen(args, cwd):
        calls.append(list(args))
        return replies[len(calls) - 1]
    return popen


class EngineLeanTest(unittest.TestCase):
    def test_for_translation_marks_cli_engines_only(self):
        cfg = {"engine": "claude", "claude": {"model": "opus"}, "codex": {}, "openai": {"model": "m"}}
        out = engines.for_translation(cfg)
        self.assertTrue(out["claude"]["lean"] and out["codex"]["lean"])
        self.assertEqual(out["claude"]["model"], "opus")
        self.assertNotIn("lean", out["openai"])
        self.assertNotIn("lean", cfg["claude"])  # 原设置不改（问 AI 还用它）

    def run_claude(self, c, outcomes):
        calls = []

        def communicate(proc, text, timeout, cancel):
            calls.append(proc)
            r = outcomes[len(calls) - 1]
            if isinstance(r, Exception):
                raise r
            return r

        ok = json.dumps({"type": "result", "subtype": "success", "result": "译文", "usage": {}})
        outcomes = [ok if o == "ok" else o for o in outcomes]
        with mock.patch.object(engines, "claude_path", lambda c: "claude"), \
                mock.patch.object(engines, "_popen", lambda args, cwd: list(args)), \
                mock.patch.object(engines, "_communicate", communicate):
            return engines.run_claude(c, "p", Path(".")), calls

    def test_claude_lean_uses_tools_read_and_keeps_model(self):
        text, calls = self.run_claude({"lean": True, "model": "opus", "reasoning_effort": "high"}, ["ok"])
        self.assertEqual(text, "译文")
        self.assertIn("--tools", calls[0])
        self.assertEqual(calls[0][calls[0].index("--tools") + 1], "Read")
        self.assertIn("opus", calls[0])
        self.assertIn("high", calls[0])
        _, calls = self.run_claude({"model": "opus"}, ["ok"])  # 问 AI：不加
        self.assertNotIn("--tools", calls[0])

    def test_claude_falls_back_when_option_unknown(self):
        text, calls = self.run_claude({"lean": True}, [engines.EngineError("error: unknown option '--tools'"), "ok"])
        self.assertEqual(text, "译文")
        self.assertIn("--tools", calls[0])
        self.assertNotIn("--tools", calls[1])

    def test_claude_other_errors_not_retried(self):
        with self.assertRaises(engines.EngineError):
            self.run_claude({"lean": True}, [engines.EngineError("network down")])
