"""Refresh the English catalog and all language editions of the leaderboard."""
import argparse
import datetime
import json
import os
from pathlib import Path
import re
from urllib.error import HTTPError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
ROW = re.compile(r"^\| \[([^\]]+)\]\(https://github\.com/([\w.-]+/[\w.-]+)\) \| ([\d,]+|—) \| (.*) \|$", re.M)
MARKERS = re.compile(r"<!-- stars:start -->.*?<!-- stars:end -->", re.S)
ZH_CATALOG = re.compile(r"<!-- catalog:start -->.*?<!-- catalog:end -->", re.S)
CATEGORIES = {
    "Figure Skills and Generators": ("绘图技能与生成工具", "作図スキルと生成ツール", "그림 스킬과 생성 도구"),
    "Neural Network Diagrams": ("神经网络架构图", "ニューラルネットワーク構成図", "신경망 구조도"),
    "Agent Figures and Workflows": ("Agent 论文图与工作流", "エージェントの図とワークフロー", "에이전트 그림과 워크플로"),
    "Post-Training Methods and Systems": ("后训练方法与系统", "事後学習の手法とシステム", "후학습 방법과 시스템"),
    "Editable Diagrams and Vector Tools": ("可编辑图与矢量工具", "編集可能な図とベクターツール", "편집 가능한 도식과 벡터 도구"),
    "Results Plots and Figure Reproduction": ("结果图与图表复现", "実験結果のプロットと図の再現", "결과 그래프와 그림 재현"),
    "Figure Generation Research and Benchmarks": ("图形生成研究与基准", "図の生成研究とベンチマーク", "그림 생성 연구와 벤치마크"),
}
EDITIONS = (
    ("README.md", "Category Leaders", "Category | #1 Repository | Stars | Full ranking", "Most stars in this catalog", "View all", "Updated"),
    ("README.zh-CN.md", "分类榜首", "分类 | 第一名仓库 | Stars | 完整排名", "收录仓库总榜第一", "查看全部", "更新时间"),
    ("README.ja.md", "カテゴリ別ランキング", "カテゴリ | 1位のリポジトリ | Stars | 全順位", "収録リポジトリの総合1位", "すべて見る", "更新日"),
    ("README.ko.md", "카테고리별 순위", "카테고리 | 1위 저장소 | Stars | 전체 순위", "수록 저장소 종합 1위", "전체 보기", "업데이트"),
)


def refresh_catalog(readme, fetch):
    standings = []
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
            if fetch is None:
                count = int(original.replace(",", "")) if original != "—" else None
            else:
                count = fetch(repo)
            rows.append((count, label, repo, description))
        rows.sort(key=lambda row: (row[0] is None, -(row[0] or 0), row[2].lower()))
        count, label, repo, _ = rows[0]
        leader = f"[{label}](https://github.com/{repo})" if count is not None else "—"
        standings.append((title, leader, count))
        table = "\n".join(
            f"| [{label}](https://github.com/{repo}) | {f'{count:,}' if count is not None else '—'} | {description} |"
            for count, label, repo, description in rows
        )
        sections[index + 1] = body[:matches[0].start()] + table + body[matches[-1].end():]
    if not standings:
        raise ValueError("No catalog entries found")
    return "".join(sections), standings


def insert_leaderboard(readme, standings, date, edition):
    _, title, columns, overall_label, view_all, snapshot_label = EDITIONS[edition]
    note = f"{snapshot_label} {date} (UTC+8)"
    ranked = sorted(standings, key=lambda row: -row[2] if row[2] is not None else 1)
    _, winner, winning_count = ranked[0]
    overall = []
    if winning_count is not None:
        overall = [f"**{overall_label}** · {winner} · **{winning_count:,} ★**", ""]
    leaders = []
    for category, leader, count in ranked:
        label = CATEGORIES[category][edition - 1] if edition and category in CATEGORIES else category
        anchor = (label if edition == 1 else category).lower().replace(" ", "-")
        prefix = "./README.md" if edition in (2, 3) else ""
        stars = f"{count:,}" if count is not None else "—"
        leaders.append(f"| {label} | {leader} | {stars} | [{view_all} →]({prefix}#{anchor}) |")
    board = "\n".join([
        "<!-- stars:start -->", f"## 🏆 {title}", "", *overall,
        f"| {columns} |", "| --- | --- | ---: | --- |",
        *leaders, "", note, "", "<!-- stars:end -->",
    ])
    result, replacements = MARKERS.subn(lambda _: board, readme)
    if replacements != 1:
        raise ValueError(f"Expected one leaderboard block in {EDITIONS[edition][0]}")
    return result


def insert_chinese_catalog(readme, english):
    translations = {row[2].lower(): row[4] for row in ROW.finditer(readme)}
    sections = re.split(r"(?m)(^## .+\n)", english)
    catalog = ["<!-- catalog:start -->"]
    for index in range(1, len(sections), 2):
        category = sections[index][3:].strip()
        rows = list(ROW.finditer(sections[index + 1]))
        if not rows:
            continue
        title = CATEGORIES.get(category, (category,))[0]
        catalog.extend([f"## {title}", "", "| 仓库 | Stars | 用途 |", "| --- | ---: | --- |"])
        for row in rows:
            label, repo, count, description = row.groups()
            description = translations.get(repo.lower(), description)
            catalog.append(f"| [{label}](https://github.com/{repo}) | {count} | {description} |")
        catalog.append("")
    catalog.append("<!-- catalog:end -->")
    result, replacements = ZH_CATALOG.subn(lambda _: "\n".join(catalog), readme)
    if replacements != 1:
        raise ValueError("Expected one catalog block in README.zh-CN.md")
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
    try:
        with urlopen(request, timeout=20) as response:
            return json.load(response)["stargazers_count"]
    except HTTPError as exc:
        if exc.code in (404, 410):
            return None
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", action="store_true", help="Use existing README counts")
    args = parser.parse_args()
    paths = [ROOT / edition[0] for edition in EDITIONS]
    texts = [path.read_text(encoding="utf-8") for path in paths]
    date = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).date()
    if args.snapshot:
        saved_block = MARKERS.search(texts[0])
        saved_date = re.search(r"\d{4}-\d{2}-\d{2}", saved_block[0]) if saved_block else None
        if saved_date:
            date = datetime.date.fromisoformat(saved_date[0])
    texts[0], standings = refresh_catalog(texts[0], None if args.snapshot else github_stars)
    texts[1] = insert_chinese_catalog(texts[1], texts[0])
    rendered = [insert_leaderboard(text, standings, date, index) for index, text in enumerate(texts)]
    for path, text in zip(paths, rendered):
        path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
