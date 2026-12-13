"""Conservative, local checks on paired English and Vietnamese fields."""
import re
from collections import Counter

from ..app.i18n import tr
from ..engines import engines
from . import codeblocks, sentences

_CITE = re.compile(r"\[\d+(?:\s*[,;–\-]\s*\d+)*\]")
_NUMBER = re.compile(r"(?<!\w)[+−-]?\d+(?:[.,]\d+)*(?:[eE][+−-]?\d+)?(?:\s*%)?")
_LINK = re.compile(r"(?<=\]\()[^)\r\n]+(?=\))")


def _facts(text):
    chunks = codeblocks.parts(text)
    code = chunks[1::2]
    prose = " ".join(chunks[::2])
    math = Counter(m.group().strip() for m in sentences.MATH_SPANS.finditer(prose))
    prose = sentences.MATH_SPANS.sub(" ", prose)
    targets = Counter(m.group() for m in _LINK.finditer(prose) if m.group().startswith("#"))
    prose = _LINK.sub(" ", prose)
    cites = Counter("".join(c.split()) for c in _CITE.findall(prose))
    numbers = Counter("".join(n.split()).replace("−", "-").replace(",", ".")
                      for n in _NUMBER.findall(_CITE.sub(" ", prose)))
    return code, math, cites, numbers, targets


def check(key, original, translated):
    if not isinstance(original, str) or not original.strip():
        return
    if not isinstance(translated, str) or not translated.strip() or _facts(original) != _facts(translated):
        raise engines.EngineError(tr("译文 {id} 改动了公式、代码、引用或数据，请重试", id=key))


def blocks(items):
    for b in items:
        if b.get("type") in ("para", "heading"):
            check(b["id"], b.get("en"), b.get("zh"))
        if b.get("type") == "list":
            for i, item in enumerate(b.get("items") or []):
                check(f"{b['id']}#{i}", item.get("en"), item.get("zh"))
        check(b["id"] + "#caption", b.get("caption_en"), b.get("caption_zh"))
        if b.get("image_zh"):
            check(b["id"] + "#image", b.get("image_en"), b["image_zh"])


def fill(originals, translations):
    for key, original in originals.items():
        if key not in translations:
            continue  # The normal resume path will request just the missing keys.
        value = translations[key]
        if key.endswith("#head"):
            if not isinstance(value, list) or len(value) != len(original):
                raise engines.EngineError(tr("译文 {id} 改动了公式、代码、引用或数据，请重试", id=key))
            for source_row, row in zip(original, value):
                if not isinstance(row, list) or len(source_row) != len(row):
                    raise engines.EngineError(tr("译文 {id} 改动了公式、代码、引用或数据，请重试", id=key))
                for source, cell in zip(source_row, row):
                    check(key, source, cell)
        else:
            check(key, original, value)
