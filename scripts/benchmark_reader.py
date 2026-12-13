"""Offline, pinned public PDF checks. Run from the repository root with -m."""
import argparse
import hashlib
import json
import re
import tempfile
import time
import unicodedata
from pathlib import Path

from easyread import __version__
from easyread.chat import chat
from easyread.library.store import Workspace, write_json_atomic
from easyread.pdf import pdfwork

# First-page reading order, second-page evidence and an interior page.
CASES = {
    "2305.18290": ("92cb3a2b71362acda98a789b03d88688fd33cf5fcf13f81d2b1de30ee7d3b67a",
                   ["Your Language Model is Secretly", "policy in closed form", "significant hyperparameter tuning"],
                   "function for compatibility with the dataset", 14, "Fine-tuning language models from human preferences"),
    "1512.03385": ("1e0651b6810ecba34a3dbc5b5b0209226f889004607c1f203540a48d64e5a93a",
                   ["Deeper neural networks", "deeper than VGG nets [41]", "Driven by the significance of depth"],
                   "our identity shortcuts are never closed", 7, "This 110-layer network converges well"),
    "2204.01075": ("ffe747c69935602e9a721480310f0ab8d70a590e4f7fc9ab3edaa2ab10b18118",
                   ["Data Cards: Purposeful", "As research and industry", "we propose Data Cards"],
                   "shared understanding of lexicons", 26, "Data Card for Language Translation Dataset"),
    "0805.2368": ("dde79f18299ebf8a8d682a54b6a11a007a8e51fb5f0f0536f18a3af31b8c975c",
                  ["Journal of Machine Learning Research", "We propose a framework", "Hungarian marriage"],
                  "more accurate approximation to the asymptotic", 22, "minimal enclosing sphere problem"),
    "1712.01208": ("392f604ddcdf26dc4905fc7649dc6e68aa843d50cddcc4fcb5f1b0eed23679a0",
                   ["Indexes are models", "up to 70% in speed", "Whenever efficient data access"],
                   "radical departure from the way systems", 16, "overflow Bloom filter"),
}


def norm(text):
    return " ".join(unicodedata.normalize("NFKC", text).split())


def measure(folder, file_id, case):
    digest, first, evidence, page, extra = case
    pdf = folder / (file_id + ".pdf")
    if hashlib.sha256(pdf.read_bytes()).hexdigest() != digest:
        raise ValueError(f"PDF changed: {file_id}. Review anchors before updating SHA-256.")
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        start = time.perf_counter()
        count = pdfwork.extract_text(pdf, root / "extract")
        elapsed = time.perf_counter() - start
        raw = [(root / "extract" / f"page-{n:03}.txt").read_text(encoding="utf8") for n in range(1, count + 1)]
        texts = list(map(norm, raw))
        anchors = [(1, s) for s in first] + [(2, evidence), (page, extra)]
        offsets = [texts[n-1].find(s) for n, s in anchors]
        meta = dict(pages=[{"n": n} for n in range(1, count+1)], target="vi", page_count=count)
        write_json_atomic(root / "paper.json", {"meta": meta, "blocks": []})
        # Test raw-page evidence availability, excluding the question itself.
        question = f"Trang PDF 2 viết gì về {' '.join(evidence.split()[:3])}?"
        prompt = chat.prompt(Workspace(root), [{"role": "user", "content": question}], None, "", "codex")
        part = prompt.partition("[PDF page 2 · extracted text]")[2].split("[PDF page ", 1)[0]
        blocks = [dict(id=str(i), page=n, en=s, type="para") for i, (n, s) in enumerate(anchors)]
        write_json_atomic(root / "paper.json", {"meta": meta, "blocks": blocks})
        layout = pdfwork.locate(root)
        def located(b):
            hit = layout.get(b["id"], {})
            if hit.get("page") != b["page"] or hit.get("src") not in {"text", "head"}:
                return False
            x, y, right, bottom = hit["box"]
            return 0 <= x < right <= 1 and 0 <= y < bottom <= 1
        return dict(pages=count, seconds=round(elapsed, 3), text_chars=sum(map(len, raw)),
                    nonempty=sum(bool(t) for t in texts), anchors=sum(i >= 0 for i in offsets),
                    order=0 <= offsets[0] < offsets[1] < offsets[2], located=sum(map(located, blocks)),
                    evidence=evidence in norm(part), prompt_chars=len(prompt),
                    control_chars=sum(len(re.findall(r"[\x00-\x08\x0b-\x0c\x0e-\x1f]", t)) for t in raw))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    print(json.dumps({"version": __version__, "papers": {k: measure(args.folder, k, v)
                      for k, v in CASES.items()}}, indent=2))
