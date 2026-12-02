"""Refresh the README catalog and category leaders from GitHub."""
import argparse
import datetime
import json
import os
from pathlib import Path
import re
from urllib.request import Request, urlopen

README = Path(__file__).resolve().parents[1] / "README.md"
ROW = re.compile(r"^\| \[([^\]]+)\]\(https://github\.com/([\w.-]+/[\w.-]+)\) \| ([\d,]+|—) \| (.*) \|$", re.M)
MARKERS = re.compile(r"<!-- stars:start -->.*?<!-- stars:end -->", re.S)


def refresh(readme, fetch=None):
    updated = 0
    total = 0
    leaders = []
    sections = re.split(r"(?m)(^## .+\n)", readme)
    for index in range(1, len(sections), 2):
        title = sections[index][3:].strip()
        body = sections[index + 1]
        matches = list(ROW.finditer(body))
        if not matches:
            continue
        rows = []
        for item in matches:
            label, repo, original, description = item.groups()
            count = int(original.replace(",", "")) if original != "—" else None
            if fetch is not None:
                count = fetch(repo)
                updated += 1
            rows.append((count, label, repo, description))
        rows.sort(key=lambda row: (row[0] is None, -(row[0] or 0), row[2].lower()))
        known = sum(row[0] is not None for row in rows)
        total += len(rows)
        count, label, repo, _ = rows[0]
        leader = f"[{label}](https://github.com/{repo})" if known else "—"
        stars = f"{count:,}" if known else "—"
        leaders.append(f"| {title} | {leader} | {stars} | {known}/{len(rows)} |")
        rendered = "\n".join(
            f"| [{label}](https://github.com/{repo}) | {f'{count:,}' if count is not None else '—'} | {description} |"
            for count, label, repo, description in rows
        )
        sections[index + 1] = body[:matches[0].start()] + rendered + body[matches[-1].end():]
    if not total:
        raise ValueError("No catalog entries found")
    date = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).date()
    coverage = f"数据覆盖 **{sum(int(line.rsplit('|', 2)[1].strip().split('/')[0]) for line in leaders)}/{total}**。"
    note = f"GitHub Stars · {date}（北京时间） · {coverage}"
    if updated != total:
        note += " 榜首按已有快照计算。"
    board = "\n".join([
        "<!-- stars:start -->", "## 🏆 分类 Stars 榜首", "", note, "",
        "| 分类 | 当前榜首 | Stars | 数据覆盖 |", "| --- | --- | ---: | ---: |",
        *leaders, "", "<!-- stars:end -->",
    ])
    result, replacements = MARKERS.subn(lambda _: board, "".join(sections))
    if replacements != 1:
        raise ValueError("Expected exactly one leaderboard block")
    return result


def github_stars(repo):
    request = Request(
        f"https://api.github.com/repos/{repo}",
        headers={
            "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
            "Accept": "application/vnd.github+json",
            "User-Agent": "awesome-ai-figure-skills",
        },
    )
    with urlopen(request, timeout=20) as response:
        return json.load(response)["stargazers_count"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", action="store_true", help="Use existing README counts")
    args = parser.parse_args()
    README.write_text(refresh(README.read_text(), None if args.snapshot else github_stars))
