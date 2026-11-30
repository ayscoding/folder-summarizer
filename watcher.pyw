"""
Folder watcher: drop a file into "inbox" and get a PDF summary in "summaries".
Requires Claude Code CLI (installed and logged in) and: pip install markdown-pdf
Saved as .pyw so it runs in the background on Windows without a console window.
"""
import shutil, subprocess, time
from pathlib import Path
from markdown_pdf import MarkdownPdf, Section

# All folders live next to this script
base = Path(__file__).parent
inbox = base / "inbox"          # drop files here
out = base / "summaries"        # PDF summaries show up here
inbox.mkdir(exist_ok=True)
out.mkdir(exist_ok=True)

# Full path to the Claude CLI executable
claude = shutil.which("claude")

# Files that failed in this run, so we don't retry them forever
failed = set()


def log_error(name, message):
    """Mark a file as failed and write the reason to errors.log."""
    failed.add(name)
    with open(base / "errors.log", "a", encoding="utf-8") as log:
        log.write(f"{name}: {message}\n")


# Keep checking the inbox until the process is stopped
while True:
    for f in inbox.iterdir():
        result = out / (f.name + ".pdf")

        # Skip folders, hidden files, already summarized files and failed ones
        if not f.is_file() or f.name.startswith(".") or result.exists() or f.name in failed:
            continue

        # If the size changes within 3 seconds, the file is still being copied
        size = f.stat().st_size
        time.sleep(3)
        if not f.exists() or f.stat().st_size != size:
            continue

        # Run Claude non-interactively (-p), allowing only the Read tool for safety
        r = subprocess.run(
            [claude, "-p", f'Read the file "{f.name}" and summarize and explain it in English. Output only the summary in Markdown.',
             "--allowedTools", "Read"],
            cwd=inbox, capture_output=True, text=True, encoding="utf-8",
            creationflags=subprocess.CREATE_NO_WINDOW)  # no popup window

        if r.returncode != 0:
            log_error(f.name, r.stderr or r.stdout)
            continue

        # Convert Claude's Markdown output into a PDF
        try:
            pdf = MarkdownPdf(toc_level=0)
            pdf.add_section(Section(r.stdout, toc=False))
            pdf.save(result)
        except Exception as e:
            log_error(f.name, e)

    # Wait before checking again
    time.sleep(5)
