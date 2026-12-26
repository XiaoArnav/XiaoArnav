"""Render public merged pull request statistics without third-party dependencies."""
from __future__ import annotations

import argparse
import collections
import datetime as dt
import html
import json
from pathlib import Path
import urllib.parse
import urllib.request

API = "https://api.github.com/search/issues"
USER = "XiaoArnav"
START = dt.date(2008, 1, 1)
PAGE_SIZE = 100
LIMIT = 1000


def api_search(query, page):
    params = urllib.parse.urlencode({
        "q": query, "per_page": PAGE_SIZE, "page": page,
        "sort": "created", "order": "asc",
    })
    request = urllib.request.Request(
        f"{API}?{params}", headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "XiaoArnav-profile-stats",
            "X-GitHub-Api-Version": "2022-11-28",
        })
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def repository_name(item):
    u = urllib.parse.urlparse(item["repository_url"])
    parts = u.path.strip("/").split("/")
    if u.scheme != "https" or u.netloc != "api.github.com" or len(parts) != 3 or parts[0] != "repos":
        raise ValueError("Unexpected repository URL")
    return "/".join(parts[1:])


def collect(search, username=USER, start=START, end=None):
    """Partition large searches by PR creation date; fail on incomplete data."""
    end = end or dt.datetime.now(dt.timezone.utc).date()
    seen = {}

    def fetch(first, last):
        query = f"author:{username} is:pr is:merged is:public created:{first}..{last}"
        first_page = search(query, 1)
        total = first_page["total_count"]
        if first_page.get("incomplete_results") is not False:
            raise RuntimeError("GitHub search returned incomplete results")
        if total > LIMIT:
            if first == last:
                raise RuntimeError("Over 1,000 results on a single date")
            middle = first + (last - first) // 2
            fetch(first, middle)
            fetch(middle + dt.timedelta(days=1), last)
            return
        items = list(first_page["items"])
        for page in range(2, (total + PAGE_SIZE - 1) // PAGE_SIZE + 1):
            result = search(query, page)
            if result.get("incomplete_results") is not False or result["total_count"] != total:
                raise RuntimeError("Search changed while paginating")
            items.extend(result["items"])
        if len(items) != total:
            raise RuntimeError("Search returned an unexpected item count")
        for item in items:
            if item["id"] in seen:
                raise RuntimeError("Duplicate search result")
            author = item["user"]
            login = author["login"].casefold()

            if "pull_request" not in item:
                raise ValueError("Unexpected item type")

            repo = repository_name(item)

            if author.get("id") == 198982749 and login in ("copilot", "copilot[bot]"):
                seen[item["id"]] = None
                continue

            if login != username.casefold():
                raise ValueError("Unexpected author")

            seen[item["id"]] = repo

    if start > end:
        raise ValueError("Start date must precede end date")
    fetch(start, end)
    repositories = [repo for repo in seen.values() if repo is not None]
    excluded = len(seen) - len(repositories)

    if excluded:
        print(f"Excluded Copilot-authored PRs: {excluded}")

    return repositories


def summarize(repositories, username=USER):
    external = collections.Counter()
    for name in repositories:
        owner, _, _ = name.partition("/")
        if owner.casefold() != username.casefold():
            external[name] += 1
    ranked = sorted(external.items(), key=lambda item: (-item[1], item[0].casefold()))
    return {
        "total": len(repositories),
        "external": sum(external.values()),
        "repos": len(external),
        "top": ranked[:5],
    }


THEMES = {
    "dark": dict(bg="#1c1926", panel="#282332", line="#42394b",
                 ink="#ead7bb", muted="#c3b2aa", accent="#b36b73"),
    "light": dict(bg="#f5eddf", panel="#eee2d1", line="#d6c5af",
                  ink="#392c3a", muted="#685966", accent="#864b55"),
}


def render_svg(stats, theme, as_of=None):
    c = THEMES[theme]
    color = lambda k: c[k]
    def txt(x, y, value, size=16, color_key="ink", weight="400", family="sans-serif"):
        return (
            f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" fill="{color(color_key)}">{html.escape(str(value))}</text>'
        )
    title = "Public open-source contributions"
    result = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="960" height="448" viewBox="0 0 960 448" role="img" aria-labelledby="title desc">',
        f'<title id="title">{title}</title>',
        '<desc id="desc">Merged pull requests created by XiaoArnav in public repositories, with other-owner contributions counted separately.</desc>',
        f'<rect x="1" y="1" width="958" height="446" rx="14" fill="{color("bg")}" stroke="{color("line")}"/>',
        txt(36, 49, "Open source", 30, family="Georgia, serif"),
        txt(36, 76, "Merged pull requests · public repositories only", 15, "muted"),
    ]
    cells = [
        ("Merged PRs", stats["total"] if stats is not None else "—"),
        ("Outside my account", stats["external"] if stats is not None else "—"),
        ("Other-owner repos", stats["repos"] if stats is not None else "—"),
    ]
    for k, (label, value) in enumerate(cells):
        x = 36 + k * 300
        result.extend([
            f'<rect x="{x}" y="98" width="288" height="89" rx="8" fill="{color("panel")}"/>',
            txt(x + 16, 125, label, 14, "muted"),
            txt(x + 16, 164, f"{value:,}" if isinstance(value, int) else value, 31, weight="600"),
        ])
    result.append(txt(36, 224, "Most contributed-to external repositories", 19, weight="600"))
    ranked = stats["top"] if stats is not None else []
    if ranked:
        maximum = ranked[0][1]
        for index, (name, count) in enumerate(ranked):
            y = 259 + index * 30
            shown = name if len(name) <= 47 else name[:44] + "…"
            result.extend([
                txt(36, y, shown, 14),
                f'<rect x="440" y="{y-11}" width="405" height="10" rx="5" fill="{color("panel")}"/>',
                f'<rect x="440" y="{y-11}" width="{405*count/maximum:.2f}" height="10" rx="5" fill="{color("accent")}"/>',
                txt(865, y, f"{count:,}", 14, "ink", "600"),
            ])
    else:
        msg = "Awaiting the first successful GitHub API refresh." if stats is None else "No qualifying external merged PRs found."
        result.append(txt(36, 271, msg, 16, "muted"))
    result.append(txt(36, 423, f"GitHub Search API · {as_of} UTC" if as_of else "Initial card · no live statistics yet", 13, "muted"))
    result.append("</svg>")
    return "\n".join(result) + "\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="assets", type=Path)
    parser.add_argument("--placeholder", action="store_true")
    args = parser.parse_args()
    stats = None
    date = None
    if not args.placeholder:
        stats = summarize(collect(api_search))
        date = dt.datetime.now(dt.timezone.utc).date().isoformat()
        print(f"Public merged PRs: {stats['total']}; other-owner PRs: {stats['external']}; repositories: {stats['repos']}")
    args.out.mkdir(parents=True, exist_ok=True)
    for theme in THEMES:
        (args.out / f"stats-{theme}.svg").write_text(render_svg(stats, theme, date), encoding="utf-8")


if __name__ == "__main__":
    main()
