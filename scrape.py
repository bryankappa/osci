"""Batch scraper: downloads PDFs from arxiv and OSTI across DOE focus areas.

Usage:
    python scrape.py --total 200 --out data/
    python scrape.py --total 10 --out data/ --dry-run       # skip PDF downloads
    python scrape.py --total 200 --only arxiv               # one source only
"""
from __future__ import annotations

import argparse
import dataclasses
import json
import logging
import sys
from pathlib import Path

from tqdm import tqdm

import arxiv_source
import osti_source
from arxiv_source import Paper
from focus_areas import FOCUS_AREAS

log = logging.getLogger("scrape")

OVERSAMPLE = 4  # fetch this many candidates per (area, source) for dedup/failure slack


def fetch_candidates(sources: list[str]) -> dict[str, dict[str, list[Paper]]]:
    """Returns candidates[area_code][source] = list of Papers."""
    out: dict[str, dict[str, list[Paper]]] = {}
    bar = tqdm(FOCUS_AREAS, desc="Searching", unit="area")
    for code, title, query in bar:
        bar.set_postfix_str(code)
        out[code] = {"arxiv": [], "osti": []}
        if "arxiv" in sources:
            out[code]["arxiv"] = arxiv_source.search(query, OVERSAMPLE, code)
        if "osti" in sources:
            out[code]["osti"] = osti_source.search(query, OVERSAMPLE, code)
    return out


def allocate(
    candidates: dict[str, dict[str, list[Paper]]],
    total: int,
    sources: list[str],
) -> list[Paper]:
    """Pick up to `total` unique papers, covering all areas first, balancing sources.

    Strategy:
      - Round 1: 1 paper per area, alternating which source we try first by area
                 index (so arxiv-leaning and osti-leaning areas balance out).
      - Subsequent rounds: walk areas again, picking the next available candidate,
                 alternating source preference, until we hit `total` or exhaust.
    """
    picked: list[Paper] = []
    seen_ids: set[tuple[str, str]] = set()
    # Track how many candidates we've consumed from each (area, source) list.
    cursor: dict[tuple[str, str], int] = {}

    def next_from(code: str, source: str) -> Paper | None:
        lst = candidates.get(code, {}).get(source, [])
        i = cursor.get((code, source), 0)
        while i < len(lst):
            p = lst[i]
            i += 1
            key = (p.source, p.id)
            if key not in seen_ids:
                cursor[(code, source)] = i
                seen_ids.add(key)
                return p
        cursor[(code, source)] = i
        return None

    # Order sources so we alternate by area index; honors `sources` filter.
    def pref(idx: int) -> list[str]:
        order = ["arxiv", "osti"] if idx % 2 == 0 else ["osti", "arxiv"]
        return [s for s in order if s in sources]

    area_codes = [c for c, _, _ in FOCUS_AREAS]

    # Round 1: cover every area at least once
    for idx, code in enumerate(area_codes):
        if len(picked) >= total:
            break
        for src in pref(idx):
            p = next_from(code, src)
            if p:
                picked.append(p)
                break

    # Subsequent rounds
    while len(picked) < total:
        progress = False
        for idx, code in enumerate(area_codes):
            if len(picked) >= total:
                break
            for src in pref(idx):
                p = next_from(code, src)
                if p:
                    picked.append(p)
                    progress = True
                    break
        if not progress:
            break  # everything exhausted

    return picked


def download_all(papers: list[Paper], pdf_dir: Path, index_path: Path) -> tuple[int, int]:
    pdf_dir.mkdir(parents=True, exist_ok=True)
    done_ids = set()
    if index_path.exists():
        with open(index_path) as f:
            for line in f:
                try:
                    rec = json.loads(line)
                    done_ids.add((rec["source"], rec["id"]))
                except Exception:
                    pass

    ok = fail = 0
    with open(index_path, "a") as idx_fp:
        for p in tqdm(papers, desc="Downloading", unit="pdf"):
            if (p.source, p.id) in done_ids:
                ok += 1
                continue
            if p.source == "arxiv":
                path = arxiv_source.download_pdf(p, pdf_dir)
            else:
                path = osti_source.download_pdf(p, pdf_dir)
            if path is None:
                fail += 1
                continue
            rec = dataclasses.asdict(p)
            rec["pdf_path"] = str(path.relative_to(pdf_dir.parent))
            idx_fp.write(json.dumps(rec, ensure_ascii=False) + "\n")
            idx_fp.flush()
            ok += 1
    return ok, fail


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--total", type=int, default=200)
    ap.add_argument("--out", type=Path, default=Path("data"))
    ap.add_argument("--only", choices=["arxiv", "osti"], default=None,
                    help="Use only one source")
    ap.add_argument("--dry-run", action="store_true",
                    help="Search and allocate, but don't download PDFs")
    ap.add_argument("-v", "--verbose", action="store_true")
    args = ap.parse_args()

    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )

    sources = [args.only] if args.only else ["arxiv", "osti"]
    args.out.mkdir(parents=True, exist_ok=True)
    pdf_dir = args.out / "pdfs"
    index_path = args.out / "index.jsonl"

    print(f"Focus areas: {len(FOCUS_AREAS)}  |  Target: {args.total}  |  Sources: {sources}")
    candidates = fetch_candidates(sources)

    # Quick coverage summary
    n_with_arxiv = sum(1 for c in candidates.values() if c["arxiv"])
    n_with_osti = sum(1 for c in candidates.values() if c["osti"])
    print(f"Candidates found — arxiv covers {n_with_arxiv}/{len(FOCUS_AREAS)} areas, "
          f"osti covers {n_with_osti}/{len(FOCUS_AREAS)} areas")

    picked = allocate(candidates, args.total, sources)
    print(f"Allocated {len(picked)} papers "
          f"(arxiv={sum(1 for p in picked if p.source=='arxiv')}, "
          f"osti={sum(1 for p in picked if p.source=='osti')})")

    covered = {p.focus_area for p in picked}
    missing = [c for c, _, _ in FOCUS_AREAS if c not in covered]
    if missing:
        print(f"WARNING: {len(missing)} areas have no paper: {missing}")

    if args.dry_run:
        for p in picked[:20]:
            print(f"  [{p.focus_area}] {p.source}:{p.id}  {p.title[:80]}")
        print(f"(dry-run: not downloading)")
        return

    ok, fail = download_all(picked, pdf_dir, index_path)
    print(f"Downloaded {ok} PDFs, {fail} failures.  Index: {index_path}")


if __name__ == "__main__":
    sys.exit(main())
