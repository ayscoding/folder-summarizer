# Folder Summarizer

Drop a file into a folder and get a PDF summary back. No apps to open and no prompts to type.

## How it works

1. `watcher.pyw` checks the `inbox` folder every few seconds.
2. A new file is sent to Claude Code CLI in non-interactive mode (`claude -p`).
3. The summary and explanation are saved as a PDF in the `summaries` folder.

The `.pyw` extension makes it run in the background on Windows without a console window.

## Requirements

- Windows
- Python 3
- [Claude Code CLI](https://code.claude.com/docs), installed and logged in
- The `markdown-pdf` library

```
pip install markdown-pdf
```

## Usage

1. Double click `watcher.pyw`. The `inbox` and `summaries` folders are created automatically.
2. Drop a file into `inbox`.
3. Open the PDF in `summaries`.
4. Double click `stop.bat` to stop the watcher.

## Run on startup (optional)

Press `Win + R`, type `shell:startup`, and put a shortcut to `watcher.pyw` in that folder.

## Notes

- Text, code, PDF and image files work best. Convert Word and PowerPoint files to PDF first.
- A file is skipped if a PDF with the same name already exists in `summaries`.
- Errors are written to `errors.log`. Restart the watcher to retry a failed file.
- Each file counts against your Claude usage limits or credits.
- Claude is only pre-approved to use the Read tool. Still, avoid dropping in files you don't trust.
- File contents are sent to Anthropic for processing, so think twice before adding sensitive documents.

## Customize

Edit the prompt in `watcher.pyw` to do something else, such as reviewing code, pulling out deadlines, or writing study questions.