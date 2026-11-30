import shutil, subprocess, time
from pathlib import Path
from markdown_pdf import MarkdownPdf, Section

base = Path(__file__).parent
inbox = base / "inbox"
out = base / "summaries"
inbox.mkdir(exist_ok=True)
out.mkdir(exist_ok=True)
claude = shutil.which("claude")
failed = set()

def log_error(name, message):
    failed.add(name)
    with open(base / "errors.log", "a", encoding="utf-8") as log:
        log.write(f"{name}: {message}\n")

while True:
    for f in inbox.iterdir():
        result = out / (f.name + ".pdf")
        if not f.is_file() or f.name.startswith(".") or result.exists() or f.name in failed:
            continue
        size = f.stat().st_size
        time.sleep(3)
        if not f.exists() or f.stat().st_size != size:
            continue
        r = subprocess.run(
            [claude, "-p", f'Read the file "{f.name}" and summarize and explain it in English. Output only the summary in Markdown.',
             "--allowedTools", "Read"],
            cwd=inbox, capture_output=True, text=True, encoding="utf-8",
            creationflags=subprocess.CREATE_NO_WINDOW)
        if r.returncode != 0:
            log_error(f.name, r.stderr or r.stdout)
            continue
        try:
            pdf = MarkdownPdf(toc_level=0)
            pdf.add_section(Section(r.stdout, toc=False))
            pdf.save(result)
        except Exception as e:
            log_error(f.name, e)
    time.sleep(5)