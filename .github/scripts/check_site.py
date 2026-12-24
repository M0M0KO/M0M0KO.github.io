"""Check the generated bilingual pages after Jekyll and legacy redirects."""
import json
import re
import sys
from html import unescape
from pathlib import Path
from urllib.parse import unquote, urlsplit

root = Path(sys.argv[1] if len(sys.argv) > 1 else "_site")


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def page(path):
    return (root / path / "index.html").read_text(encoding="utf-8")


def plain(html):
    return " ".join(unescape(re.sub(r"<[^>]+>", " ", html)).split())


def identifiers(html):
    return re.findall(r'<article [^>]*?id="([^"]+)"', html)


def ranks(html):
    return set(re.findall(r"\b[\d,]+\s*/\s*\d,\d{3}\b", html.replace(" / ", "/")))


def check_language(prefix):
    home, cv, service, software, papers, projects = [
        page(prefix + slug) for slug in ("", "cv", "service", "software", "publications", "projects")
    ]
    entities = [json.loads(x) for x in re.findall(
        r'<script type="application/ld\+json">(.*?)</script>', home, re.S)]
    require(any(x.get("@type") == "Person" and x.get("name") == "Jiatao Yan"
                for x in entities), f"Missing personal profile in {prefix} homepage")
    require("{{" not in cv and "{%" not in home, "Unrendered Liquid")
    require(not re.search(r"338/1,516.{0,30}(Top |前)22%", plain(cv)), "Use exact Stanford rank")
    ranking_text = re.sub(r"10\.\d{4,9}/\S+", "", plain(home + cv))
    require(not re.search(r"\b\d+/\d{4}\b", ranking_text), "Unformatted ranking")
    date_pattern = r'<time datetime="(\d{4}-\d{2}-\d{2})"'
    dates = re.findall(date_pattern, service.split('id="kaggle"', 1)[-1].split('</table>', 1)[0])
    cv_dates = re.findall(r'Kaggle \| ' + date_pattern, cv)
    require(dates and dates == sorted(dates, reverse=True) == cv_dates,
            f"Check Kaggle dates in {prefix} service and CV")
    results = ranks(plain(service))
    require(results and ranks(plain(home)) <= results == ranks(plain(cv)),
            f"Check competition ranks in {prefix} CV and homepage")
    registrations = set(re.findall(r"\d{4}SR\d+", software))
    require(registrations and registrations == set(re.findall(r"\d{4}SR\d+", cv)),
            "Registration mismatch")
    for number in re.findall(r"\b\d{12}\.\d\b", software):
        require(number in cv, f"Missing patent application {number}")
    keys = identifiers(projects)
    require(keys and len(keys) == len(set(keys)), "Missing or duplicate project keys")
    details = re.findall(r'href="([^"]+)" rel="permalink"', projects)
    require(len(details) == len(keys), 'Missing project permalink')
    for href in details:
        detail = page(unquote(urlsplit(href).path).strip("/"))
        require("{{" not in detail and "class=\"links\"" in detail, f"Broken project {href}")
    ids = identifiers(papers)
    require(ids and len(ids) == len(set(ids)), "Missing or duplicate paper IDs")
    for card in re.findall(r"<article .*?</article>", papers, re.S):
        doi = re.search(r"10\.\d{4,9}/[a-zA-Z0-9._-]+", card)
        require(doi and doi.group() in cv, "Missing DOI in CV")
        refs = re.findall(r'<div class="tab-content".*?>(.*?)</div>', card, re.S)
        require(len(refs) == 3 and all(doi.group() in text for text in refs),
                f"Citation mismatch for {doi.group()}")
        require("<em>" in refs[1] and "copy-reference" in card, "Missing APA style or copy button")
    print(prefix or "en", len(keys), "projects,", len(ids), "publication entries")
    return set(keys), set(ids), results, registrations


require(check_language("") == check_language("cn/"), "Language versions differ")
for name in ("CV.pdf", "CV-cn.pdf"):
    file = root / "files" / name
    require(file.read_bytes().startswith(b"%PDF") and file.read_bytes() ==
            (root / "academicpages" / "files" / name).read_bytes(), f"Invalid legacy {name}")
sitemap = (root / "sitemap.xml").read_text(encoding="utf-8")
for pattern in ("paper[123].pdf", "slides[123].pdf", "bibtex1.bib", "yolov11_teaser.jpg"):
    require(not list(root.rglob(pattern)), f"Excluded artifact in output: {pattern}")
require(not re.search(r"/files/(paper|slides)[123]\.pdf", sitemap), "Template PDF in sitemap")
require("2023-YOLOv11-LCDFS" not in page("publications"), "Excluded listing found")
print("Site checks passed")
