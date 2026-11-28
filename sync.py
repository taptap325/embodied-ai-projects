"""Discover robotics projects and pin upstream revisions as Git submodules."""

import json
import os
import re
import subprocess
from datetime import date, datetime
from itertools import zip_longest
from pathlib import Path
from urllib.parse import quote, urlencode
from zoneinfo import ZoneInfo


STATE = Path("projects.json")
TOPICS = {
    "robot-learning": "机器人学习",
    "robot-manipulation": "机器人操作",
    "visual-navigation": "视觉导航",
    "embodied-ai": "具身智能",
}
LICENSES = {
    "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "ISC", "MIT", "MPL-2.0",
    "GPL-2.0", "GPL-3.0", "LGPL-2.1", "LGPL-3.0", "AGPL-3.0",
    "GPL-2.0-only", "GPL-2.0-or-later", "GPL-3.0-only", "GPL-3.0-or-later",
    "Unlicense", "Zlib",
}
NEW_PER_RUN = 4


def api(path):
    return json.loads(subprocess.check_output(["gh", "api", path], text=True))


def git(*args):
    subprocess.run(["git", *args], check=True)


def eligible(repo):
    license_id = (repo.get("license") or {}).get("spdx_id")
    return (license_id in LICENSES and not repo["private"] and not repo["fork"]
            and not repo["archived"] and not repo["disabled"])


def discover(known, first_run):
    results = []
    for topic in TOPICS:
        params = urlencode({
            "q": f"topic:{topic} is:public fork:false archived:false",
            "sort": "stars" if first_run else "updated",
            "order": "desc",
            "per_page": 40,
        })
        response = api(f"search/repositories?{params}")
        results.append([(repo, TOPICS[topic]) for repo in response["items"]])

    additions = {}
    for row in zip_longest(*results):
        for item in filter(None, row):
            repo, category = item
            key = str(repo["id"])
            if key in known or key in additions or not eligible(repo):
                continue
            additions[key] = (repo, category)
            if len(additions) == NEW_PER_RUN:
                return additions
    return additions


def pin(repo, category, previous):
    name = repo["full_name"]
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", name, re.ASCII):
        raise ValueError(f"Unexpected repository name: {name}")
    if any(part.lower() in {".", "..", ".git"} for part in name.split("/")):
        raise ValueError(f"Unexpected repository path: {name}")
    branch = quote(repo["default_branch"], safe="")
    revision = api(f"repos/{name}/commits/{branch}")["sha"]
    if not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError(f"Unexpected Git revision for {name}")
    path = previous["path"] if previous else f"projects/{name}"
    section = f"submodule.repo-{repo['id']}"
    git("config", "--file", ".gitmodules", section + ".path", path)
    git("config", "--file", ".gitmodules", section + ".url", f"https://github.com/{name}.git")
    git("update-index", "--add", "--cacheinfo", f"160000,{revision},{path}")
    return {"name": name, "category": category, "license": repo["license"]["spdx_id"],
            "path": path, "revision": revision}


def render_readme(projects, today):
    rows = [
        "# 机器人具身智能开源项目", "",
        f"最近同步于 {today}（北京时间），共收录 {len(projects)} 个项目。"
        "仓库通过 Git 子模块保存上游项目的具体版本。", "",
        "| 方向 | 上游项目 | 许可证 | 收录版本 |",
        "| --- | --- | --- | --- |",
    ]
    for project in sorted(projects.values(), key=lambda p: (p["category"], p["name"].lower())):
        name, sha = project["name"], project["revision"]
        url = f"https://github.com/{name}"
        rows.append(f"| {project['category']} | [{name}]({url}) | {project['license']} "
                    f"| [`{sha[:8]}`]({url}/commit/{sha}) |")
    rows += [
        "", "## 获取源码", "",
        "克隆时运行 `git clone --recurse-submodules <本仓库地址>`。更新本地副本时，"
        "先运行 `git pull`，再运行 `git submodule update --init --recursive`。", "",
        "## 同步规则", "",
        "GitHub Actions 每天在北京时间 09:17 检查，距上次成功同步满两个日历日时执行。"
        "可以在 Actions 页手动运行。每次更新已收录项目的版本，并最多新增四个项目。"
        "首次按星标数发现项目，后续按最近活动发现，范围为上述方向中标注了受支持开源许可证的公开仓库。"
        "上游归档、转为私有、删除或许可证无法识别时，保留上次收录记录。", "",
    ]
    Path("README.md").write_text("\n".join(rows), encoding="utf-8")


def main():
    state = json.loads(STATE.read_text()) if STATE.exists() else {}
    today = datetime.now(ZoneInfo("Asia/Shanghai")).date()
    last = state.get("last_sync")
    if last and os.environ.get("EVENT_NAME") != "workflow_dispatch":
        if (today - date.fromisoformat(last)).days < 2:
            return
    projects = state.get("projects", {})
    additions = discover(projects, not last)
    for key, previous in list(projects.items()):
        try:
            repo = api(f"repositories/{int(key)}")
        except subprocess.CalledProcessError as exc:
            # gh includes the API's HTTP status and message in its JSON output.
            try:
                status = str(json.loads(exc.output).get("status"))
            except (ValueError, TypeError):
                raise exc
            if status in {"404", "410", "451"}:
                continue
            raise
        if eligible(repo):
            projects[key] = pin(repo, previous["category"], previous)
    for key, (repo, category) in additions.items():
        projects[key] = pin(repo, category, None)
    if not projects:
        raise RuntimeError("No eligible projects found")

    STATE.write_text(json.dumps({"last_sync": str(today), "projects": projects},
                                ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    render_readme(projects, today)
    git("add", "--", ".gitmodules", STATE.name, "README.md")


if __name__ == "__main__":
    main()
