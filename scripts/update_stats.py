#!/usr/bin/env python3
"""Daily refresh of the palmfuture profile README stats.

Updates in README.md:
  - Hugging Face table: all-time downloads + likes per model
  - Interesting projects: GitHub star counts (★N)
Renders assets/stats.png (the 📊 GitHub stats card) from live GitHub + HF data.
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
STATS_PATH = REPO_DIR + "/assets/stats.png"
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


def gh_total_stars():
    out = subprocess.run(
        ["gh", "api", f"users/{HF_AUTHOR}/repos?per_page=100", "--jq", ".[].stargazers_count"],
        capture_output=True, text=True, timeout=30,
    )
    if out.returncode != 0:
        raise RuntimeError(f"gh repos failed: {out.stderr.strip()}")
    return sum(int(x) for x in out.stdout.split() if x.strip())


def gh_user():
    out = subprocess.run(
        ["gh", "api", f"users/{HF_AUTHOR}", "--jq", "{followers, public_repos}"],
        capture_output=True, text=True, timeout=30,
    )
    if out.returncode != 0:
        raise RuntimeError(f"gh user failed: {out.stderr.strip()}")
    d = json.loads(out.stdout)
    return d["followers"], d["public_repos"]


def gh_commits_year():
    out = subprocess.run(
        ["gh", "api", "graphql", "-f",
         "query={ user(login:\"" + HF_AUTHOR + "\") { contributionsCollection { totalCommitContributions } } }",
         "--jq", ".data.user.contributionsCollection.totalCommitContributions"],
        capture_output=True, text=True, timeout=30,
    )
    if out.returncode != 0:
        raise RuntimeError(f"gh contributions failed: {out.stderr.strip()}")
    return int(out.stdout.strip())


def gh_languages():
    out = subprocess.run(
        ["gh", "api", f"users/{HF_AUTHOR}/repos?per_page=100", "--jq", ".[].name"],
        capture_output=True, text=True, timeout=30,
    )
    if out.returncode != 0:
        raise RuntimeError(f"gh repos failed: {out.stderr.strip()}")
    totals = {}
    for name in out.stdout.split():
        if not name:
            continue
        r = subprocess.run(
            ["gh", "api", f"repos/{HF_AUTHOR}/{name}/languages", "--jq", "to_entries[] | \"\\(.key) \\(.value)\""],
            capture_output=True, text=True, timeout=30,
        )
        if r.returncode != 0:
            continue
        for line in r.stdout.splitlines():
            parts = line.split()
            if len(parts) == 2:
                totals[parts[0]] = totals.get(parts[0], 0) + int(parts[1])
    ranked = sorted(totals.items(), key=lambda kv: kv[1], reverse=True)
    return ranked


def fmt(n):
    return f"{n:,}"


def fmt_short(n):
    if n >= 1_000_000:
        return f"{n / 1_000_000:.2f}M"
    if n >= 1_000:
        return f"{n / 1_000:.1f}k"
    return str(n)


def render_stats_card(stars, commits, followers, repos, langs):
    from PIL import Image, ImageDraw, ImageFont

    W, H = 1000, 360
    img = Image.new("RGB", (W, H))
    px = img.load()
    c0 = (10, 15, 26)
    c1 = (22, 32, 48)
    for y in range(H):
        for x in range(W):
            t = (x / W * 0.7 + y / H * 0.3)
            px[x, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * t) for i in range(3))
    d = ImageDraw.Draw(img)
    teal = (45, 212, 191)
    amber = (224, 160, 47)

    def font(size, bold=False):
        fallback = None
        for idx in range(4):
            try:
                f = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", size, index=idx)
            except Exception:
                continue
            style = f.getname()[1] if len(f.getname()) > 1 else ""
            if bold and "Bold" in style:
                return f
            if not bold and "Bold" not in style and "Oblique" not in style and "Italic" not in style:
                fallback = fallback or f
        return fallback or ImageFont.load_default()

    blocks = [
        ("STARS", str(stars), teal),
        ("COMMITS", fmt_short(commits), amber),
        ("FOLLOWERS", str(followers), teal),
        ("REPOS", str(repos), teal),
    ]
    num_f = font(54, bold=True)
    lab_f = font(20)
    foot_f = font(17)
    x = 70
    for label, value, color in blocks:
        d.rectangle([x, 78, x + 46, 82], fill=color)
        d.text((x, 100), value, font=num_f, fill=(230, 237, 243))
        d.text((x, 172), label, font=lab_f, fill=(139, 148, 158))
        x += 235

    # Top languages stacked bar
    d.text((70, 225), "TOP LANGUAGES", font=lab_f, fill=(139, 148, 158))
    total = sum(b for _, b in langs) or 1
    palette = [teal, amber, (88, 166, 255), (188, 140, 255), (63, 185, 80), (139, 148, 158)]
    bx, bw, by, bh = 70, 860, 252, 12
    cx = bx
    for i, (_, b) in enumerate(langs[:6]):
        seg = int(bw * b / total)
        d.rectangle([cx, by, cx + seg, by + bh], fill=palette[i % len(palette)])
        cx += seg
    legend = "  ·  ".join(f"{n} {round(100 * b / total)}%" for n, b in langs[:5])
    d.text((70, 278), legend, font=foot_f, fill=(110, 120, 135))
    d.text((70, 320), "refreshed daily 17:00 ICT  ·  github.com/palmfuture", font=foot_f, fill=(110, 120, 135))
    img.save(STATS_PATH)


def main():
    text = open(README_PATH, encoding="utf-8").read()
    original = text
    warnings = []
    changes = []
    lines = text.split("\n")

    # --- Hugging Face table rows ---
    names = hf_model_names()
    totals_dl = 0
    totals_likes = 0
    for i, line in enumerate(lines):
        m = re.match(r"^\| \[[^\]]+\]\(https://huggingface\.co/palmfuture/([^)]+)\) \|", line)
        if not m:
            continue
        name = m.group(1)
        if name not in names:
            continue
        dl, likes = hf_stats(name)
        totals_dl += dl
        totals_likes += likes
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
    readme_changed = text != original
    if readme_changed:
        open(README_PATH, "w", encoding="utf-8").write(text)

    # --- stats card (GitHub data only) ---
    card_changed = False
    try:
        import os
        before = open(STATS_PATH, "rb").read() if os.path.exists(STATS_PATH) else None
        followers, repos = gh_user()
        render_stats_card(gh_total_stars(), gh_commits_year(), followers, repos, gh_languages())
        after = open(STATS_PATH, "rb").read()
        card_changed = before != after
        if card_changed:
            changes.append("stats card re-rendered")
    except Exception as e:
        warnings.append(f"stats card render failed: {e}")

    if readme_changed or card_changed:
        subprocess.run(["git", "add", "README.md", "assets/stats.png"], cwd=REPO_DIR, check=True)
        subprocess.run(
            ["git", "commit", "-m", "Daily stats refresh: README numbers + stats card", "-m", TRAILER],
            cwd=REPO_DIR, check=True,
        )
        subprocess.run(["git", "push", "origin", "main"], cwd=REPO_DIR, check=True, capture_output=True)
        print("committed and pushed")
    else:
        print("no changes")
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