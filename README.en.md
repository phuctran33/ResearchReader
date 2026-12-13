# ResearchReader

ResearchReader is a Windows desktop reader for scientific papers. It pairs the original PDF with Vietnamese translations, saves anchored highlights and notes, and answers questions using the paper as context. It is a fork of [EasyRead](https://github.com/Edwardxlai/easyread) under the [MIT license](LICENSE).

[Tài liệu tiếng Việt](README.md)

Version 1.1 prioritizes the PDF page mentioned in your question. Vietnamese translation checks compare math, code, numbers and numeric citations before saving paired text. If a check fails, compare with the PDF and retry a smaller range. See the [QA report](docs/QA_REPORT.md), [benchmark](docs/BENCHMARK.md) and [known limitations](docs/KNOWN_ISSUES.md).

## Install on Windows x64

1. [Download the latest ResearchReader installer (.exe)](https://github.com/phuctran33/ResearchReader/releases/latest/download/ResearchReader-Setup.exe).
2. Run the downloaded file, follow the setup prompts, then open **ResearchReader** from the Start menu.

To update, close ResearchReader and run the same installer. Select the existing installation folder if prompted. The installer is unsigned.

### Enable translation and AI questions

You can import and read PDFs right after installing. To use AI features, install the official Codex CLI, run `codex login` with ChatGPT, and check the connection in **Settings → Models**. Version `0.177.4` was verified on Windows. [Codex CLI](https://learn.chatgpt.com/docs/developer-commands?surface=cli) · [Security and data](docs/SECURITY.md)

Import a PDF, open it, and select **Translate to Vietnamese**. Use **Bilingual** and the original page panel to compare the text with the PDF. You can ask AI about a selection or the paper, save an answer to paper notes, edit the glossary, and export your notes as Markdown. Focus mode hides auxiliary panels. AI requests send the necessary passages and page images to OpenAI. The library and saved results are local.

In **Settings → Reading**, choose a light or dark theme, an app background, an accent color, a reading background, and the library list density. For a neutral library and toolbar, choose **Graphite** under **App background**. **Reading background** can override the color behind the article text. Preview your choices and click **Save** to keep them. From the reader, open **Aa → More settings…** to reach the same controls.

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
