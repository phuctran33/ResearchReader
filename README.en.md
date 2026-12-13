# ResearchReader

ResearchReader is a Windows desktop reader for scientific papers. It pairs the original PDF with Vietnamese translations, saves anchored highlights and notes, and answers questions using the paper as context. It is a fork of [EasyRead](https://github.com/Edwardxlai/easyread) under the [MIT license](LICENSE).

[Tài liệu tiếng Việt](README.md)

Version 1.1 prioritizes the PDF page mentioned in your question. Vietnamese translation checks compare math, code, numbers and numeric citations before saving paired text. If a check fails, compare with the PDF and retry a smaller range. See the [QA report](docs/QA_REPORT.md), [benchmark](docs/BENCHMARK.md) and [known limitations](docs/KNOWN_ISSUES.md).

## Install and read

Run `ResearchReader-Setup-1.1.0.exe` from `dist/electron` after building. To use the AI features, install the official Codex CLI, run `codex login`, and verify the ChatGPT sign-in with `codex login status` or from the app's model settings. The installed CLI must expose the security options described in the security document. Version `0.177.4` was verified on Windows. [Codex CLI](https://learn.chatgpt.com/docs/developer-commands?surface=cli) · [Security and data](docs/SECURITY.md)

Import a PDF, open it, and select **Translate to Vietnamese**. Use **Bilingual** and the original page panel to compare the text with the PDF. You can ask AI about a selection or the paper, save an answer to paper notes, edit the glossary, and export your notes as Markdown. Focus mode hides auxiliary panels. AI requests send the necessary passages and page images to OpenAI. The library and saved results are local.

## Build on Windows

Use CPython 3.11 x64 and Node.js 24. The Windows lock file pins the backend dependencies used for the installer.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements-windows.lock
.\.venv\Scripts\python.exe -m pip install --no-deps --no-build-isolation -e .
npm.cmd ci
npm.cmd run dev
```

Use `npm.cmd run dist:win` to build the x64 installer. Use `python scripts/smoke_backend.py` from the virtual environment to check the bundled backend. Local builds may be unsigned. See [verification](docs/VERIFICATION.md) for the tests run on this release.
