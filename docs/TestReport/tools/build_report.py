import pathlib, datetime
d = pathlib.Path(__file__).resolve().parents[1]
parts = ["01-testing-requirements.md"] + sorted(p.name for p in d.glob("02-test-cases-*.md")) + ["03-testing-code.md", "04-testing-results.md"]
out = ["# Aspirra — Test Report", "",
 "**Course:** CSE454 — Advanced Software Engineering, Alamein International University  ",
 "**Repository:** https://github.com/AIU-SoftWave/Aspirra  ",
 "**Tools:** xUnit, Moq, GitHub Actions  ",
 f"**Date:** {datetime.date.today()}", "",
 "**Team:** Ahmed Mohamed Ahmed (Leader), Yomna Mohamed Fekry, Arwa Mohey Hamdy, Mostafa Khamis Abozead, Muhammed Hany Hamdy", "",
 "## Contents", "1. Testing Requirements", "2. Test Cases (one section per member)", "3. Testing Code", "4. Testing Results", ""]
for p in parts:
    out += ['\\newpage', "", (d / p).read_text(encoding="utf-8"), ""]
(d / "report.md").write_text("\n".join(out), encoding="utf-8")

import re, subprocess, shutil, pathlib as _pl

if shutil.which("pandoc"):
    txt = (d / "report.md").read_text(encoding="utf-8")
    for a, c in (("—", "--"), ("→", "->"), ("·", "|"), ("…", "...")):
        txt = txt.replace(a, c)
    def tt(m):
        body = m.group(1)
        if not body.startswith("TC_"):
            return m.group(0)
        return "`\\texttt{" + body.replace("_", "\\_\\allowbreak{}") + "}`{=latex}"
    txt = re.sub(r"`([^`]+)`", tt, txt)
    tmp = d / "report.pdf.tmp.md"
    tmp.write_text(txt, encoding="utf-8")
    subprocess.run(["pandoc", str(tmp), "-o", str(d / "report.pdf"), "--pdf-engine=pdflatex",
                    "-V", "geometry:margin=1.5cm", "-V", "geometry:landscape", "-V", "colorlinks=true",
                    "--toc", "--toc-depth=2"], check=True, cwd=d)
    tmp.unlink()
else:
    chrome = shutil.which("chromium") or shutil.which("google-chrome") or shutil.which("google-chrome-stable")
    if not chrome:
        hits = sorted(_pl.Path.home().glob(".cache/ms-playwright/chromium-*/chrome-linux*/chrome"))
        chrome = str(hits[-1]) if hits else None
    if not chrome:
        raise RuntimeError("Neither pandoc nor Chromium found to render report.pdf")
    md = (d / "report.md").read_text(encoding="utf-8").replace("\\newpage", '<div class="page-break"></div>')
    tmp_md = d / "report.pdf.tmp.md"
    tmp_html = d / "report.pdf.tmp.html"
    tmp_md.write_text(md, encoding="utf-8")
    body = subprocess.check_output(["npx", "--yes", "marked", "--gfm", "-i", str(tmp_md)], text=True, cwd=d)
    css = """
    @page { size: A4 landscape; margin: 12mm; }
    body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 9pt; line-height: 1.4; color: #1f2328; }
    h1, h2, h3, h4 { break-after: avoid; page-break-after: avoid; color: #0b2545; }
    h1 { font-size: 16pt; border-bottom: 1.5px solid #d0d7de; padding-bottom: 4px; }
    h2 { font-size: 12.5pt; margin-top: 14px; }
    h3 { font-size: 10.5pt; margin-top: 10px; }
    table { width: 100%; border-collapse: collapse; margin: 8px 0 12px; font-size: 8pt; table-layout: auto; }
    th, td { border: 1px solid #d0d7de; padding: 4px 6px; text-align: left; vertical-align: top; word-break: break-word; }
    th { background: #f6f8fa; font-weight: 600; }
    tr { break-inside: avoid; page-break-inside: avoid; }
    code { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 7.5pt; background: #f6f8fa; padding: 1px 3px; border-radius: 3px; overflow-wrap: anywhere; }
    pre { background: #f6f8fa; padding: 8px; border-radius: 4px; overflow-x: auto; }
    a { color: #0969da; text-decoration: none; }
    .page-break { page-break-before: always; break-before: page; }
    """
    tmp_html.write_text(f"<!doctype html><html><head><meta charset='utf-8'><style>{css}</style></head><body>{body}</body></html>", encoding="utf-8")
    subprocess.run([chrome, "--headless", "--disable-gpu", "--no-sandbox",
                    "--no-pdf-header-footer", f"--print-to-pdf={d / 'report.pdf'}", tmp_html.as_uri()], check=True)
    tmp_md.unlink()
    tmp_html.unlink()
