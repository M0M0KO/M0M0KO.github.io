"""Render both public CVs from a production Jekyll build with Chromium.

Run from the repository root after building. Supply an empty task directory
outside the checkout, inspect the PDFs, then copy just the two PDFs to files/.
"""
import argparse
from pathlib import Path
import subprocess

def render(browser, scratch):
    site = Path('_site')
    css = (site / 'assets/css/academic.css').read_text(encoding='utf-8')
    scratch.mkdir(parents=True, exist_ok=True)
    for prefix, stem in [('', 'CV'), ('cn/', 'CV-cn')]:
        html = (site / prefix / 'cv/index.html').read_text(encoding='utf-8')
        link = '<link rel="stylesheet" href="/assets/css/academic.css">'
        if link not in html or 'class="reference"' not in html:
            raise ValueError(f'Unexpected CV layout: {stem}')
        start = html.index('<div class="cv-head">')
        end = html.index('</section>', html.index('<section class="second">', start)) + len('</section>')
        lang = 'zh-CN' if prefix else 'en'
        html = (f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8">'
                f'<title>Jiatao Yan · CV</title><style>{css}</style></head>'
                f'<body class="cv">{html[start:end]}</body></html>')
        html = html.replace('href="/', 'href="https://momokoyjt.top/')
        html = html.replace('<link rel="icon" href="https://momokoyjt.top/images/favicon.ico">', '')
        src = scratch / (stem + '.html')
        pdf = src.with_suffix('.pdf')
        src.write_text(html, encoding='utf-8')
        subprocess.run([
            browser, '--headless', '--disable-background-networking', '--disable-sync',
            '--no-first-run', '--no-default-browser-check', '--disable-extensions',
            '--user-data-dir=' + str(scratch / 'print-profile'),
            '--no-pdf-header-footer', '--print-to-pdf=' + str(pdf), src.as_uri(),
        ], check=True, timeout=60)
        if not pdf.read_bytes().startswith(b'%PDF'):
            raise ValueError(f'Output is not a PDF: {stem}')

if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('browser', help='Chrome or Chromium executable')
    cli.add_argument('scratch', type=Path)
    args = cli.parse_args()
    dest = args.scratch.resolve()
    if dest.is_relative_to(Path.cwd().resolve()):
        cli.error('Use a directory outside the repository.')
    render(args.browser, dest)
