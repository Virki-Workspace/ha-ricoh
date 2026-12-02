"""Print, copy and scan jobs: the current queue and the history, as the device's job list shows them.

As guest the device masks user and file names (********); as administrator it shows them. Both pages are tables with a
header row (No., User Name, File Name, ...); the function column is an icon whose title names the function.
"""
from __future__ import annotations

import html as _html
import re

LIST = "websys/jobList/jobListGetList.cgi"
HISTORY = "websys/jobList/jobListGetHistory.cgi"

_CELL = re.compile(r"<t[dh]\b([^>]*)>(.*?)</t[dh]>", re.S | re.I)


def _text(fragment: str) -> str:
    alt = re.search(r"<img[^>]+(?:title|alt)=['\"]([^'\"]+)['\"]", fragment, re.I)
    t = _html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", fragment))).strip()
    return t or (alt.group(1).strip() if alt else "")


def parse_jobs(raw: str) -> dict:
    """{"waiting": int | None, "jobs": [{column: value}]} from either job page. Column names come from the
    page's own headers (div.listTitle); rows are the cells with class listData."""
    body = re.sub(r"<script\b.*?</script>", "", raw, flags=re.S | re.I)
    m = re.search(r"Waiting Job\(s\)(?:\s|<[^>]+>)*:(?:\s|<[^>]+>)*(\d+)", body)
    waiting = int(m.group(1)) if m else None
    header = [_text(h) for h in re.findall(r'<div class="listTitle">(.*?)</div>', body, re.S | re.I)]
    jobs = []
    for row in re.findall(r"<tr\b[^>]*>((?:(?!<tr\b).)*?class=\"listData\".*?)</tr>", body, re.S | re.I):
        cells = [_text(c) for c in re.findall(r'<td\b[^>]*class="listData"[^>]*>(.*?)</td>', row, re.S | re.I)]
        if header and len(cells) == len(header):
            jobs.append({h: v for h, v in zip(header, cells) if h})
    return {"waiting": waiting, "jobs": jobs}


async def job_list(w, admin: bool = True) -> dict:
    """{"waiting", "current": [...], "history": [...]} (history newest first, as the device lists it)."""
    cur = parse_jobs(await w.raw(LIST, admin=admin))
    hist = parse_jobs(await w.raw(HISTORY, admin=admin))
    return {"waiting": cur["waiting"], "current": cur["jobs"], "history": hist["jobs"]}
