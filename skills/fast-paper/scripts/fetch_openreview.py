#!/usr/bin/env python3
"""Fetch recent accepted papers (and optional reviews) across ICLR, ICML, and NeurIPS via OpenReview API v2."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

OPENREVIEW_SEARCH_URL = "https://api2.openreview.net/notes/search"
CONFERENCES = ("ICLR", "ICML", "NeurIPS")
EXCLUDED_VENUE_MARKERS = (
    "rejected",
    "withdrawn",
    "desk_reject",
    "desk reject",
    "submitted to",
)

# Default OpenReview query terms keyed by fast-paper sub-track IDs.
SUBTRACK_DEFAULT_QUERIES: dict[str, str] = {
    "1A": "vision language action VLA robot manipulation",
    "1B": "world action model video policy robotics",
    "1C": "robot agent code as policy ROS embodied",
    "1D": "dexterous manipulation sim2real reinforcement learning",
    "2A": "LLM agent computer use tool calling",
    "2B": "test-time scaling reasoning RLVR GRPO",
    "2C": "agent memory context compression RAG",
    "2D": "activation steering preference alignment LLM",
    "3A": "multimodal LLM visual reasoning grounding",
    "3B": "flow matching video diffusion caching editing",
    "3C": "autonomous driving VLA 3D spatial reasoning",
    "4A": "molecular design drug discovery optimization",
    "4B": "protein design inverse folding co-folding binder structure",
    "4C": "neural operator PDE materials scientific discovery",
    "5A": "KV cache speculative decoding LLM inference",
    "5B": "synthetic data selection continual learning collapse",
}


def _extract_value(field: Any) -> Any:
    """Return unwrapped OpenReview v2 field content."""
    if isinstance(field, dict) and "value" in field:
        return field["value"]
    return field


def _is_accepted_submission(note: dict[str, Any], allow_submitted: bool = False) -> bool:
    """Check whether a forum note represents an accepted conference paper."""
    content = note.get("content", {})
    venueid = str(_extract_value(content.get("venueid", "")) or "").lower()
    venue = str(_extract_value(content.get("venue", "")) or "").lower()
    combined = f"{venueid} {venue}".strip()
    if not combined:
        return False
    if any(marker in combined for marker in EXCLUDED_VENUE_MARKERS):
        return allow_submitted and "submitted to" in combined
    return True


def _venue_priority(note: dict[str, Any]) -> int:
    """Sort oral/spotlight papers ahead of posters."""
    venue = str(_extract_value(note.get("content", {}).get("venue", "")) or "").lower()
    if "oral" in venue:
        return 0
    if "spotlight" in venue:
        return 1
    return 2


def _candidate_years(base_year: int | None = None) -> list[int]:
    """Return current and previous conference years in descending recency."""
    year = base_year if base_year is not None else dt.datetime.now(dt.timezone.utc).year
    return [year, year - 1]


def _search_openreview(term: str, group: str, source: str = "forum", limit: int = 20) -> list[dict[str, Any]]:
    """Query OpenReview API v2 search endpoint with pure stdlib HTTP."""
    params = urllib.parse.urlencode(
        {
            "term": term,
            "group": group,
            "source": source,
            "limit": str(limit),
        }
    )
    url = f"{OPENREVIEW_SEARCH_URL}?{params}"
    req = urllib.request.Request(url, headers={"User-Agent": "fast-paper-skill/0.2"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    return payload.get("notes", [])


def _fetch_conference_papers(
    conf: str,
    query: str,
    target_count: int,
    base_year: int | None = None,
    allow_submitted: bool = False,
) -> tuple[str, list[dict[str, Any]], list[str]]:
    """Fetch accepted papers for one conference, falling back from current to prior year."""
    errors: list[str] = []
    for year in _candidate_years(base_year):
        group = f"{conf}.cc/{year}/Conference"
        try:
            notes = _search_openreview(query, group=group, source="forum", limit=max(target_count * 4, 15))
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError) as exc:
            errors.append(f"{group}: {exc}")
            continue
        accepted = [n for n in notes if _is_accepted_submission(n, allow_submitted=allow_submitted)]
        if accepted:
            accepted.sort(key=_venue_priority)
            return group, accepted[:target_count], errors
    return f"{conf}.cc", [], errors


def _fetch_reviews_for_paper(title: str, group: str, forum_id: str, max_reviews: int = 2) -> list[dict[str, Any]]:
    """Retrieve matching reviewer strengths/weaknesses for a specific forum ID."""
    short_title = " ".join(title.split()[:8])
    try:
        replies = _search_openreview(short_title, group=group, source="reply", limit=15)
    except (urllib.error.HTTPError, urllib.error.URLError):
        return []

    matched: list[dict[str, Any]] = []
    for rep in replies:
        if rep.get("forum") != forum_id:
            continue
        content = rep.get("content", {})
        if not any(k in content for k in ("strengths_and_weaknesses", "strengths", "weaknesses", "overall_recommendation", "rating")):
            continue
        matched.append(
            {
                "rating": _extract_value(content.get("overall_recommendation") or content.get("rating") or ""),
                "summary": _extract_value(content.get("summary") or ""),
                "strengths": _extract_value(content.get("strengths") or ""),
                "weaknesses": _extract_value(content.get("weaknesses") or ""),
                "strengths_and_weaknesses": _extract_value(content.get("strengths_and_weaknesses") or ""),
            }
        )
        if len(matched) >= max_reviews:
            break
    return matched


def _summarize_paper(note: dict[str, Any], group: str, with_reviews: bool = False) -> dict[str, Any]:
    """Normalize an OpenReview submission note into a compact reading record."""
    content = note.get("content", {})
    forum_id = note.get("forum") or note.get("id") or ""
    title = str(_extract_value(content.get("title", "")) or "").strip()
    record: dict[str, Any] = {
        "id": forum_id,
        "url": f"https://openreview.net/forum?id={forum_id}",
        "group": group,
        "venue": str(_extract_value(content.get("venue", "")) or "").strip(),
        "title": title,
        "keywords": _extract_value(content.get("keywords", [])) or [],
        "tldr": str(_extract_value(content.get("TLDR", "")) or "").strip(),
        "lay_summary": str(_extract_value(content.get("lay_summary", "")) or "").strip(),
        "abstract": str(_extract_value(content.get("abstract", "")) or "").strip(),
    }
    if with_reviews and forum_id and title:
        record["reviews"] = _fetch_reviews_for_paper(title, group, forum_id)
    return record


def allocate_quotas(total: int, num_buckets: int = 3) -> list[int]:
    """Split total papers evenly across conferences (e.g., 10 -> [4, 3, 3])."""
    base, rem = divmod(total, num_buckets)
    return [base + (1 if idx < rem else 0) for idx in range(num_buckets)]


def collect_papers(
    query: str,
    total: int = 10,
    with_reviews_count: int = 3,
    base_year: int | None = None,
    allow_submitted: bool = False,
) -> list[dict[str, Any]]:
    """Collect up to `total` accepted papers across ICLR, ICML, and NeurIPS."""
    quotas = allocate_quotas(total, len(CONFERENCES))
    pools: list[tuple[str, list[dict[str, Any]]]] = []
    all_errors: list[str] = []
    for conf in CONFERENCES:
        group, notes, errors = _fetch_conference_papers(
            conf,
            query=query,
            target_count=total,
            base_year=base_year,
            allow_submitted=allow_submitted,
        )
        pools.append((group, notes))
        all_errors.extend(errors)

    selected: list[tuple[str, dict[str, Any]]] = []
    seen_ids: set[str] = set()

    # First pass: fulfill per-conference quotas.
    for (group, notes), quota in zip(pools, quotas):
        taken = 0
        for note in notes:
            fid = note.get("forum") or note.get("id")
            if not fid or fid in seen_ids:
                continue
            seen_ids.add(fid)
            selected.append((group, note))
            taken += 1
            if taken >= quota:
                break

    # Second pass: top up any shortfall from remaining conferences.
    if len(selected) < total:
        for group, notes in pools:
            for note in notes:
                if len(selected) >= total:
                    break
                fid = note.get("forum") or note.get("id")
                if not fid or fid in seen_ids:
                    continue
                seen_ids.add(fid)
                selected.append((group, note))

    if not selected and all_errors:
        raise RuntimeError("; ".join(all_errors[:3]))

    results: list[dict[str, Any]] = []
    for idx, (group, note) in enumerate(selected[:total]):
        results.append(_summarize_paper(note, group=group, with_reviews=(idx < with_reviews_count)))
    return results


def render_markdown(papers: list[dict[str, Any]], query: str) -> str:
    """Format fetched papers as a concise Markdown reading digest for an agent."""
    lines = [
        f"# OpenReview Reading Pack ({len(papers)} papers for `{query}`)",
        "",
    ]
    for idx, p in enumerate(papers, 1):
        lines.append(f"## {idx}. {p['title']}")
        lines.append(f"- **Venue**: {p['venue']} | **URL**: {p['url']}")
        if p.get("keywords"):
            lines.append(f"- **Keywords**: {', '.join(str(k) for k in p['keywords'][:6])}")
        if p.get("tldr"):
            lines.append(f"- **TL;DR**: {p['tldr']}")
        elif p.get("lay_summary"):
            lines.append(f"- **Lay Summary**: {p['lay_summary']}")
        lines.append(f"- **Abstract**: {p['abstract']}")
        for r_idx, rev in enumerate(p.get("reviews", []), 1):
            rating = rev.get("rating") or "N/A"
            body = rev.get("strengths_and_weaknesses") or f"Strengths: {rev.get('strengths', '')} | Weaknesses: {rev.get('weaknesses', '')}"
            snippet = " ".join(str(body).split())[:550]
            lines.append(f"- **Review {r_idx} ({rating})**: {snippet}")
        lines.append("")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--query", help="Domain search query (e.g., 'molecular design drug discovery').")
    parser.add_argument("--track", help="Optional fast-paper sub-track ID (e.g., 4A, 4B, 1A, 1B, 1C).")
    parser.add_argument("--total", type=int, default=10, help="Total papers across ICLR, ICML, and NeurIPS (default: 10).")
    parser.add_argument("--with-reviews", type=int, default=3, help="Fetch reviewer feedback for first N papers (default: 3).")
    parser.add_argument("--year", type=int, default=None, help="Override base conference year (defaults to current UTC year).")
    parser.add_argument("--allow-submitted", action="store_true", help="Include unaccepted submissions if accepted pool is empty.")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    args = parser.parse_args(argv)

    query = args.query or (SUBTRACK_DEFAULT_QUERIES.get(args.track.upper()) if args.track else None)
    if not query:
        parser.error("Provide either --query or a valid --track ID (e.g., 4A, 1B).")

    try:
        papers = collect_papers(
            query=query,
            total=args.total,
            with_reviews_count=args.with_reviews,
            base_year=args.year,
            allow_submitted=args.allow_submitted,
        )
    except Exception as exc:  # noqa: BLE001
        print(f"ERROR: Failed to fetch OpenReview papers: {exc}", file=sys.stderr)
        return 1

    if not papers:
        print(f"ERROR: No OpenReview papers found for query '{query}'.", file=sys.stderr)
        return 1

    if args.format == "json":
        print(json.dumps(papers, ensure_ascii=False, indent=2))
    else:
        print(render_markdown(papers, query))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
