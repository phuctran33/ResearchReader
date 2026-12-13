"""Create synthetic papers with real page images for isolated browser tests."""
import io
import shutil
import sys
from pathlib import Path

from pypdf import PdfReader, PdfWriter

from easyread.library.store import empty_discussion, empty_reader, write_json_atomic
from easyread.pdf.pdfwork import render_pages
from scripts.smoke_backend import probe_pdf


def create(home, count):
    write_json_atomic(home / "config.json", {"engine": "none", "check_updates": False, "auto_translate": False})
    write_json_atomic(home / "prefs.json", {"ui": {"language": "zh"}})
    root = home / "library" / "sample0"
    root.mkdir(parents=True)
    writer = PdfWriter()
    for _ in range(3):
        writer.append(PdfReader(io.BytesIO(probe_pdf())))
    writer.write(root / "source.pdf")
    pages = render_pages(root / "source.pdf", root / "pages", scale=1)
    shutil.copytree(root / "pages", root / "figures")
    blocks = [dict(type="math", id="eq2", page=1, tex="x^2", tag="2")]
    for i in range(1, 4):
        blocks.append(dict(type="figure", page=i, num=str(i), id=f"f{i}", src=f"figures/page-{i:03d}.webp",
                           caption_en=f"Figure {i}", caption_zh=f"图 {i}"))
        blocks.extend(dict(type="para", id=f"p{i}-{j}", page=i, en=f"Example paragraph {i}.{j}.",
                           zh=f"第{i}页第{j}段。读者可以从笔记里的摘录回到原文，重新打开论文后仍能找到当时正在核对的段落。")
                      for j in range(1, 21))
    meta = dict(pages=pages, page_count=3, title_zh="阅读样例", target="zh", pdf="source.pdf")
    write_json_atomic(root / "paper.json", dict(schema=2, blocks=blocks, meta=meta,
                                                translation={"done_pages": [1, 2, 3], "gaps_checked": True}))
    write_json_atomic(root / "reader.json", empty_reader())
    write_json_atomic(root / "discussion.json", empty_discussion())
    for i in range(1, count):
        shutil.copytree(root, root.parent / f"sample{i}")


if __name__ == "__main__":
    create(Path(sys.argv[1]), int(sys.argv[2]))
