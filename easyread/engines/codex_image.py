"""The isolated Codex session has no image generation capability."""
from ..app.i18n import tr
from .engines import Cancelled, EngineError


def edit(options: dict, source: bytes, prompt: str, cancel, meter=None) -> bytes:
    if cancel.is_set():
        raise Cancelled()
    raise EngineError(tr("ResearchReader 已关闭 Codex 译图功能"))
