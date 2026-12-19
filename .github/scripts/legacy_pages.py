"""Publish the old project URLs from the personal site's built output."""
from html import escape
from pathlib import Path
from shutil import copy2
from urllib.parse import quote


def build(site):
    legacy = site / "academicpages"
    required = ("index.html", "cn/index.html", "cv/index.html", "cn/cv/index.html",
                "publications/index.html", "files/CV.pdf", "files/CV-cn.pdf")
    for path in required:
        if not (site / path).is_file():
            raise FileNotFoundError(path)
    if legacy.exists():
        raise FileExistsError("Refusing to overwrite an existing academicpages directory")

    # Collect before writing to avoid mirroring the redirects themselves.
    paths = [p.relative_to(site) for p in site.rglob("*") if p.is_file()]
    for path in paths:
        dest = legacy / path
        if path.suffix.lower() == ".html" and path.as_posix() != "404.html":
            dest.parent.mkdir(parents=True, exist_ok=True)
            target = "/" + quote(path.as_posix().removesuffix("index.html")
                                 if path.name == "index.html" else path.as_posix())
            href = escape(target, quote=True)
            dest.write_text(f"""<!doctype html>
<html lang="en"><meta charset="utf-8">
<title>Jiatao Yan | Page moved</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{href}">
<script>location.replace("{href}" + location.search + location.hash);</script>
<meta http-equiv="refresh" content="0;url={href}">
<p>This page has moved. <a href="{href}">Continue to the main site</a>.</p>
</html>
""", encoding="utf-8")
        elif path.parts[0] in ("files", "images") or path.as_posix() == "feed.xml":
            # Direct PDF links must still return the file, even without JavaScript.
            dest.parent.mkdir(parents=True, exist_ok=True)
            copy2(site / path, dest)


if __name__ == "__main__":
    build(Path("_site"))
