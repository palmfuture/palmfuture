#!/usr/bin/env python3
"""Daily refresh of the palmfuture profile README stats.

Updates in README.md:
  - Hugging Face table: all-time downloads + likes per model
  - Interesting projects: GitHub star counts (★N)
Commits and pushes to main only when something changed. Aborts without
committing on any fetch error.
"""
import json
import re
import subprocess
import sys
import urllib.request

REPO_DIR = "/Users/palmfuture/workspaces/palmfuture"
README_PATH = REPO_DIR + "/README.md"
HF_AUTHOR = "palmfuture"
TRAILER = "Co-authored-by: OpenBot <335604065+openbotgit[bot]@users.noreply.github.com>"


def get_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "palmfuture-profile-stats"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def hf_model_names():
    data = get_json(f"https://huggingface.co/api/models?author={HF_AUTHOR}&limit=100")
    return [m["id"].split("/", 1)[1] for m in data]


def hf_stats(name):
    d = get_json(
        f"https://huggingface.co/api/models/{HF_AUTHOR}/{name}"
        "?expand[]=downloadsAllTime&expand[]=likes"
    )
    return d.get("downloadsAllTime", 0), d.get("likes", 0)


def gh_stars(name):
    try:
        out = subprocess.run(
            ["gh", "api", f"repos/{HF_AUTHOR}/{name}", "--jq", ".stargazers_count"],
            capture_output=True, text=True, timeout=30,
        )
        if out.returncode == 0 and out.stdout.strip():
            return int(out.stdout.strip())
    except Exception:
        pass
    return get_json(f"https://api.github.com/repos/{HF_AUTHOR}/{name}").get("stargazers_count", 0)


def fmt(n):
    return f"{n:,}"


def main():
    text = open(README_PATH, encoding="utf-8").read()
    original = text
    warnings = []
    changes = []
    lines = text.split("\n")

    # --- Hugging Face table rows ---
    names = hf_model_names()
    for i, line in enumerate(lines):
        m = re.match(r"^\| \[[^\]]+\]\(https://huggingface\.co/palmfuture/([^)]+)\) \|", line)
        if not m:
            continue
        name = m.group(1)
        if name not in names:
            continue
        dl, likes = hf_stats(name)
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != 4:
            warnings.append(f"unexpected row shape for {name}: {line}")
            continue
        new_dl = ("**" + fmt(dl) + "**") if cells[2].startswith("**") else fmt(dl)
        new_likes = ("**" + str(likes) + "**") if cells[3].startswith("**") else str(likes)
        if new_dl != cells[2] or new_likes != cells[3]:
            changes.append(f"table {name}: {cells[2]} -> {new_dl}, {cells[3]} -> {new_likes}")
            lines[i] = f"| {cells[0]} | {cells[1]} | {new_dl} | {new_likes} |"
    for name in names:
        if f"(https://huggingface.co/palmfuture/{name})" not in text:
            warnings.append(f"new HF model missing from table: {name}")

    # --- project star counts ---
    for i, line in enumerate(lines):
        m = re.match(
            r"^- \*\*\[([^\]]+)\]\(https://github\.com/palmfuture/([^)]+)\)\*\*(?: (★\d+))?( — .*)$",
            line,
        )
        if not m:
            continue
        link_name, repo_name, old_tag, rest = m.group(1), m.group(2), m.group(3), m.group(4)
        tag = f"★{gh_stars(repo_name)}"
        if old_tag != tag:
            changes.append(f"stars {repo_name}: {old_tag or '(none)'} -> {tag}")
            lines[i] = f"- **[{link_name}](https://github.com/palmfuture/{repo_name})** {tag}{rest}"

    text = "\n".join(lines)
    if text == original:
        print("no changes")
    else:
        open(README_PATH, "w", encoding="utf-8").write(text)
        subprocess.run(["git", "add", "README.md"], cwd=REPO_DIR, check=True)
        subprocess.run(
            ["git", "commit", "-m", "Daily stats refresh: HF downloads/likes + GitHub stars", "-m", TRAILER],
            cwd=REPO_DIR, check=True,
        )
        subprocess.run(["git", "push", "origin", "main"], cwd=REPO_DIR, check=True, capture_output=True)
        print("committed and pushed")
    for c in changes:
        print("change:", c)
    for w in warnings:
        print("warning:", w)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:
        print(f"abort, nothing committed: {e}", file=sys.stderr)
        sys.exit(1)