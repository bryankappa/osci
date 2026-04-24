"""arxiv search + PDF download."""
from __future__ import annotations

import logging
from dataclasses import dataclass
from pathlib import Path

import arxiv

log = logging.getLogger(__name__)

_client = arxiv.Client(page_size=25, delay_seconds=3, num_retries=3)


@dataclass
class Paper:
    source: str
    id: str
    title: str
    authors: list[str]
    abstract: str
    published: str
    pdf_url: str
    landing_url: str
    focus_area: str


def search(query: str, max_results: int, focus_area: str) -> list[Paper]:
    s = arxiv.Search(
        query=query,
        max_results=max_results,
        sort_by=arxiv.SortCriterion.Relevance,
    )
    out: list[Paper] = []
    try:
        for r in _client.results(s):
            out.append(Paper(
                source="arxiv",
                id=r.get_short_id(),
                title=r.title.strip().replace("\n", " "),
                authors=[a.name for a in r.authors],
                abstract=(r.summary or "").strip().replace("\n", " "),
                published=r.published.isoformat() if r.published else "",
                pdf_url=r.pdf_url,
                landing_url=r.entry_id,
                focus_area=focus_area,
            ))
    except Exception as e:
        log.warning("arxiv search failed for %s: %s", focus_area, e)
    return out


MAX_PDF_BYTES = 10 * 1024 * 1024  # 10 MB cap


def download_pdf(paper: Paper, out_dir: Path) -> Path | None:
    # strip version suffix for filenames; keep unique by id
    safe_id = paper.id.replace("/", "_")
    dest = out_dir / f"arxiv_{safe_id}.pdf"
    if dest.exists() and dest.stat().st_size > 0:
        return dest
    try:
        import requests
        r = requests.get(paper.pdf_url, timeout=60, stream=True,
                         headers={"User-Agent": "osti-arxiv-scraper/0.1"})
        r.raise_for_status()
        cl = r.headers.get("Content-Length")
        if cl and cl.isdigit() and int(cl) > MAX_PDF_BYTES:
            log.info("arxiv skip %s: Content-Length %s > %d", paper.id, cl, MAX_PDF_BYTES)
            r.close()
            return None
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
            log.info("arxiv skip %s: exceeded %d bytes mid-stream", paper.id, MAX_PDF_BYTES)
            dest.unlink(missing_ok=True)
            return None
        if dest.stat().st_size < 1024:
            dest.unlink(missing_ok=True)
            return None
        return dest
    except Exception as e:
        log.warning("arxiv pdf download failed %s: %s", paper.id, e)
        dest.unlink(missing_ok=True)
        return None
