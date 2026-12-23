"""UMCS local review and explicit, PR-based releases."""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import time
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from build_site import BASE, PAGES, build, preview_html

REPO = "UMCS-website/aspire-website"
ORIGIN = f"https://github.com/{REPO}"
REVIEW = Path(".local/site-review.json")


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def confirm(question):
    require(input(question + " [y/N] ").strip().lower() == "y", "中止しました。")


def comment(prompt, default=""):
    value = input(prompt + (f" [{default}]" if default else "") + " > ").strip() or default
    require(value and any(c.isascii() and c.isalpha() for c in value),
            "英語のコメントを入力してください。")
    return value


def generate(out):
    subprocess.run(["node", "--check", "script.js"], check=True)
    build(Path("."), out, False)
    build(Path("."), out / "preview", True)
    # Compare the files actually shown to the reviewer, including images.
    digest = hashlib.sha256()
    for file in sorted(out.rglob("*")):
        if file.is_file():
            digest.update(file.relative_to(out).as_posix().encode() + b"\0")
            digest.update(hashlib.sha256(file.read_bytes()).digest())
    return {"branch": git("branch", "--show-current"), "site": digest.hexdigest()}


def local(port):
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "site"
        snapshot = generate(out)
        handler = partial(SimpleHTTPRequestHandler, directory=str(out))
        with ThreadingHTTPServer(("127.0.0.1", port), handler) as server:
            REVIEW.parent.mkdir(exist_ok=True)
            REVIEW.write_text(json.dumps(snapshot), encoding="utf-8")
            url = f"http://127.0.0.1:{server.server_port}/"
            print(f"作業ブランチ {snapshot['branch']}\n通常表示 {url}\nプレビュー表示 {url}preview/")
            print("停止は Control+C。編集したら再起動してください。", flush=True)
            try:
                server.serve_forever()
            except KeyboardInterrupt:
                pass


class GitHub:
    def __init__(self):
        # Use the existing HTTPS credential helper, never command-line token arguments.
        token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
        if not token:
            result = subprocess.run(
                ["git", "credential", "fill"], input=f"url={ORIGIN}.git\n\n",
                env={**os.environ, "GIT_TERMINAL_PROMPT": "0"}, capture_output=True, text=True)
            token = dict(line.split("=", 1) for line in result.stdout.splitlines()
                         if "=" in line).get("password")
        require(token, "GitHubのHTTPS認証を確認してください。")
        self.token = token

    def __call__(self, path, data=None, method=None):
        request = Request(f"https://api.github.com/repos/{REPO}/{path}",
                          headers={"Authorization": "Bearer " + self.token,
                                   "Content-Type": "application/json"},
                          data=json.dumps(data).encode() if data is not None else None,
                          method=method)
        with urlopen(request, timeout=30) as response:
            return json.load(response)


def find_pr(api, head, target):
    query = urlencode({"state": "open", "base": target,
                       "head": REPO.split("/")[0] + ":" + head})
    existing = api("pulls?" + query)
    return existing[0] if existing else None


def create_pr(api, head, target, title):
    review = ("Review the entire release in Files changed and on the shared preview. "
              "Use Approve on the latest revision to authorize publication."
              if target == "main" else "Verify the affected pages in both languages.")
    return api("pulls", {
        "head": head, "base": target, "title": title,
        "body": f"{title}\n\nShared preview: {BASE}preview/\n"
                f"{review} Check site must pass."
    })


def check_reviews(api, path, pr):
    # GitHub returns reviews in chronological order. Comments do not revoke votes.
    latest = {}
    page = 1
    while True:
        batch = api(f"{path}/reviews?per_page=100&page={page}")
        for review in batch:
            if review["state"] in {"APPROVED", "CHANGES_REQUESTED", "DISMISSED"}:
                latest[review["user"]["login"]] = review
        if len(batch) < 100:
            break
        page += 1
    require(not any(r["state"] == "CHANGES_REQUESTED" for r in latest.values()),
            "公開前にPRの修正依頼を解決してください。")
    if pr["base"]["ref"] != "main":
        return
    for login, review in latest.items():
        if (review["state"] == "APPROVED" and review["commit_id"] == pr["head"]["sha"]
                and review["user"]["type"] == "User" and login != pr["user"]["login"]
                and api(f"collaborators/{login}/permission")["permission"] in {"admin", "maintain", "write"}):
            return
    raise SystemExit("公開用PRの最新版への承認待ちです。Approve 後に ./site production を再実行してください。")


def integrate(api, pr, head, target, sha, base, title):
    print(pr["html_url"], flush=True)
    path = "pulls/" + str(pr["number"])
    for _ in range(60):
        pr = api(path)
        require(pr["head"]["sha"] == sha and pr["base"]["sha"] == base
                and pr["head"]["repo"]["full_name"] == REPO
                and pr["head"]["ref"] == head and pr["base"]["ref"] == target,
                "PRの対象が変わりました。差分を再確認してください。")
        require(pr["state"] == "open" and not pr["draft"],
                "PRの状態をGitHubで確認してください。")
        state = pr["mergeable_state"]
        require(state not in {"dirty", "blocked", "behind"},
                "競合、承認待ち、または保護ルールがあります。PRを確認してから再実行してください。")
        checks = api(f"commits/{sha}/check-runs?per_page=100")["check_runs"]
        failures = [c["name"] for c in checks if c["conclusion"] not in (None, "success", "skipped", "neutral")]
        require(not failures, "チェック失敗 " + ", ".join(failures))
        if (state == "clean" and pr["mergeable"]
                and any(c["name"] == "check" and c["conclusion"] == "success" for c in checks)
                and all(c["status"] == "completed" for c in checks)):
            check_reviews(api, path, pr)
            result = api(path + "/merge", {"sha": sha, "merge_method": "merge",
                                          "commit_title": title + f" (#{pr['number']})"}, "PUT")
            require(result["merged"], "マージされていません。PRを確認してください。")
            return result["sha"]
        time.sleep(5)
    raise SystemExit("チェック待ちです。GitHubでPRを確認し、同じコマンドを再実行してください。")


def verify(api, target, sha):
    preview = target == "preview"
    url = BASE + ("preview/" if preview else "")
    print(f"{target} にマージ済み。Pages の反映待ち {url}", flush=True)
    for _ in range(60):
        runs = api("actions/runs?per_page=50")["workflow_runs"]
        pushes = [r for r in runs if r["event"] == "push" and r["head_sha"] == sha
                  and r["name"] == ("Check site" if preview else "Pages")]
        if pushes:
            push = pushes[0]
            require(push["conclusion"] in (None, "success"), push["html_url"])
            pages = [r for r in runs if r["name"] == "Pages" and r["event"] == "workflow_run"
                     and r["id"] > push["id"]] if preview else pushes
            if pages:
                run = pages[0]
                require(run["conclusion"] in (None, "success"), run["html_url"])
                if run["conclusion"] == "success":
                    require(api("commits/" + target)["sha"] == sha, "公開対象が更新されています。")
                    print(run["html_url"])
                    break
        time.sleep(8)
    else:
        raise SystemExit("マージ済みですが配信未確認です。GitHub Actionsを確認してください。")
    for name in (*PAGES, "styles.css", "script.js"):
        with urlopen(url + name + "?v=" + sha, timeout=30) as response:
            data = response.read()
        expected = subprocess.check_output(["git", "show", f"{sha}:{name}"])
        if preview and name in PAGES:
            expected = preview_html(expected.decode(), name).encode()
        require(data == expected, f"{name} の配信内容が一致しません。")
    print(f"配信確認済み {url}")


def check_private_files(cached=False):
    scan = subprocess.run(["git", "grep", "-q", "-F", *(["--cached"] if cached else []),
                           "-e", "docs.google.com/" + "spreadsheets/d/"])
    require(scan.returncode == 1, "管理表URLの混入がないか確認してください。")


def preview(api, base):
    head = git("branch", "--show-current")
    require(head and head not in {"main", "preview"}, "作業ブランチに切り替えてください。")
    require(git("merge-base", "HEAD", base) == base,
            "previewが進んでいます。最新のorigin/previewを取り込み、再度ローカル確認してください。")
    with tempfile.TemporaryDirectory() as tmp:
        current = generate(Path(tmp) / "site")
    require(REVIEW.exists() and json.loads(REVIEW.read_text()) == current,
            "./site local で現在の表示を確認してください。")
    subprocess.run(["git", "status", "--short", "--untracked-files=all"], check=True)
    new = [f for f in git("ls-files", "-z", "--others", "--exclude-standard").split("\0") if f]
    require(not git("ls-files", "--", ".local"), ".local/ はGitに含められません。")
    dirty = bool(git("status", "--porcelain"))
    if dirty:
        staged = set(git("diff", "--cached", "--name-only", "-z").split("\0")) - {""}
        unstaged = set(git("diff", "--name-only", "-z").split("\0")) - {""}
        require(not staged.intersection(unstaged),
                "一部だけステージされたファイルがあります。対象の差分を確認してください。")
        git("diff", "--check", "HEAD")
    if new:
        confirm("上記の新規ファイル（??）をすべてGitに含めますか？ 内部資料は.local/に移してください。")
    require(dirty or git("diff", "--name-only", base, "HEAD"), "公開する変更がありません。")
    print(git("diff", "--stat", base))
    title = comment("英語のコミットメッセージ", "" if dirty else git("log", "-1", "--format=%s"))
    confirm(f"ローカル表示と全差分を確認済みですか？ {head} → preview に公開します。")
    if dirty:
        if new:
            git("--literal-pathspecs", "add", "--", *new)
        git("add", "-u")
        git("diff", "--cached", "--check")
        check_private_files(cached=True)
        with tempfile.TemporaryDirectory() as tmp:
            require(generate(Path(tmp) / "site") == current, "表示内容が変わりました。再確認してください。")
        git("commit", "-m", title)
    require(not git("status", "--porcelain"), "コミット後に変更があります。再確認してください。")
    sha = git("rev-parse", "HEAD")
    require(not git("ls-tree", "-r", "--name-only", sha, "--", ".local"),
            "コミットに.local/が含まれています。")
    check_private_files()
    subprocess.run(["git", "push", "-u", "origin", head], check=True)
    pr = find_pr(api, head, "preview") or create_pr(api, head, "preview", title)
    return integrate(api, pr, head, "preview", sha, base, title)


def production(api, base, sha):
    require(not git("status", "--porcelain"), "未コミットの変更があります。先に整理してください。")
    require(git("diff", "--name-only", base, sha), "本番との差分がありません。")
    require(not git("diff", "--name-only", git("merge-base", base, sha), base),
            "mainに独自の変更があります。先にpreviewへ同期し、再レビューしてください。")
    print(git("diff", "--stat", base, sha))
    print(git("log", "--format=%s", "--no-merges", base + ".." + sha))
    pr = find_pr(api, "preview", "main")
    if not pr:
        title = comment("公開用PRの英語タイトル", "Publish reviewed site updates")
        confirm("preview → main の公開用PRを作成しますか？ この段階では公開されません。")
        pr = create_pr(api, "preview", "main", title)
        print(f"公開用PRを作成しました。{pr['html_url']}")
        print("GitHubで最新版の承認を受けてから ./site production を再実行してください。")
        return None

    print(f"公開用PR {pr['html_url']}")
    require(pr["head"]["sha"] == sha and pr["base"]["sha"] == base,
            "対象ブランチが更新されました。差分を確認して再実行してください。")
    require(not pr["draft"], "公開用PRがドラフトです。")
    check_reviews(api, "pulls/" + str(pr["number"]), pr)
    title = comment("本番用マージコミットの英語メッセージ", pr["title"])
    confirm("最新版への承認を確認しました。preview → main に正式公開しますか？")
    return integrate(api, pr, "preview", "main", sha, base, title)


def main():
    parser = argparse.ArgumentParser(prog="./site", description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("local").add_argument("--port", type=int, default=8000)
    commands.add_parser("preview")
    commands.add_parser("production")
    args = parser.parse_args()
    if args.command == "local":
        return local(args.port)
    for options in [[], ["--push"]]:
        require(git("remote", "get-url", *options, "--all", "origin").removesuffix(".git") == ORIGIN,
                "originの取得先・送信先がUMCSのHTTPSリポジトリと一致しません。")
    git("fetch", "origin", "main", "preview")
    api = GitHub()
    preview_sha = git("rev-parse", "origin/preview")
    if args.command == "preview":
        target = "preview"
        merged = preview(api, preview_sha)
    else:
        target = "main"
        merged = production(api, git("rev-parse", "origin/main"), preview_sha)
        if merged is None:
            return
    git("fetch", "origin", target)
    verify(api, target, merged)


if __name__ == "__main__":
    try:
        main()
    except HTTPError as error:
        sys.exit(f"GitHubまたはPagesの応答 {error.code}。PRとActionsを確認してください。")
    except (EOFError, KeyboardInterrupt):
        sys.exit("中断しました。GitとPRの状態を確認してください。")
    except (OSError, URLError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))
