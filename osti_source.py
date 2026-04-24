"""OSTI.gov search + PDF download via the public v1 records API."""
from __future__ import annotations

import logging
import time
from pathlib import Path

import requests

from arxiv_source import Paper

log = logging.getLogger(__name__)

API_URL = "https://www.osti.gov/api/v1/records"
HEADERS = {
    "Accept": "application/json",
    "User-Agent": "osti-arxiv-scraper/0.1 (research)",
}
_last_call = [0.0]
MIN_INTERVAL = 1.0  # be polite to osti.gov


def _throttle():
    elapsed = time.time() - _last_call[0]
    if elapsed < MIN_INTERVAL:
        time.sleep(MIN_INTERVAL - elapsed)
    _last_call[0] = time.time()


def _pdf_url(record: dict) -> str | None:
    """Try to pull a direct PDF URL from an OSTI record."""
    for link in record.get("links", []) or []:
        rel = (link.get("rel") or "").lower()
        href = link.get("href") or ""
        if rel == "fulltext" and href:
            return href
    # Fallback: some records expose top-level product_url/fulltext_url
    for key in ("fulltext_url", "product_url"):
        v = record.get(key)
        if isinstance(v, str) and v:
            return v
    return None


def _landing_url(record: dict) -> str:
    osti_id = record.get("osti_id") or record.get("id") or ""
    return f"https://www.osti.gov/biblio/{osti_id}" if osti_id else ""


def _authors(record: dict) -> list[str]:
    out = []
    for a in record.get("authors", []) or []:
        if isinstance(a, str):
            out.append(a)
        elif isinstance(a, dict):
            first = a.get("first_name") or a.get("given_name") or ""
            last = a.get("last_name") or a.get("family_name") or ""
            name = (f"{first} {last}").strip() or a.get("name") or ""
            if name:
                out.append(name)
    return out


def search(query: str, max_results: int, focus_area: str) -> list[Paper]:
    _throttle()
    params = {
        "q": query,
        "rows": max_results,
        "sort": "relevance",
    }
    try:
        r = requests.get(API_URL, params=params, headers=HEADERS, timeout=30)
        r.raise_for_status()
        data = r.json()
    except Exception as e:
        log.warning("osti search failed for %s: %s", focus_area, e)
        return []

    records = data if isinstance(data, list) else data.get("records", [])
    out: list[Paper] = []
    for rec in records:
        pdf = _pdf_url(rec)
        if not pdf:
            continue  # no full text — skip, user wants PDFs
        osti_id = str(rec.get("osti_id") or rec.get("id") or "")
        if not osti_id:
            continue
        out.append(Paper(
            source="osti",
            id=osti_id,
            title=(rec.get("title") or "").strip(),
            authors=_authors(rec),
            abstract=(rec.get("description") or rec.get("abstract") or "").strip(),
            published=str(rec.get("publication_date") or ""),
            pdf_url=pdf,
            landing_url=_landing_url(rec),
            focus_area=focus_area,
        ))
    return out


MAX_PDF_BYTES = 10 * 1024 * 1024  # 10 MB cap


def download_pdf(paper: Paper, out_dir: Path) -> Path | None:
    dest = out_dir / f"osti_{paper.id}.pdf"
    if dest.exists() and dest.stat().st_size > 0:
        return dest
    try:
        _throttle()
        r = requests.get(paper.pdf_url, headers=HEADERS, timeout=90,
                         stream=True, allow_redirects=True)
        r.raise_for_status()
        cl = r.headers.get("Content-Length")
        if cl and cl.isdigit() and int(cl) > MAX_PDF_BYTES:
            log.info("osti skip %s: Content-Length %s > %d", paper.id, cl, MAX_PDF_BYTES)
            r.close()
            return None
        ct = (r.headers.get("Content-Type") or "").lower()
        written = 0
        oversize = False
        with open(dest, "wb") as f:
            for chunk in r.iter_content(chunk_size=65536):
                written += len(chunk)
                if written > MAX_PDF_BYTES:
                    oversize = True
                    break
                f.write(chunk)
        if oversize:
            log.info("osti skip %s: exceeded %d bytes mid-stream", paper.id, MAX_PDF_BYTES)
            dest.unlink(missing_ok=True)
            return None
        # Some OSTI fulltext links serve HTML landing pages instead of PDFs.
        if dest.stat().st_size < 1024 or ("pdf" not in ct and not _looks_like_pdf(dest)):
            dest.unlink(missing_ok=True)
            return None
        return dest
    except Exception as e:
        log.warning("osti pdf download failed %s: %s", paper.id, e)
        dest.unlink(missing_ok=True)
        return None


def _looks_like_pdf(path: Path) -> bool:
    try:
        with open(path, "rb") as f:
            return f.read(5) == b"%PDF-"
    except Exception:
        return False
