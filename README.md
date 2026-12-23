# UMCS website

[Official site](https://umcs-website.github.io/aspire-website/) · [Shared preview](https://umcs-website.github.io/aspire-website/preview/)

The bilingual site uses static HTML, CSS and JavaScript. Both URLs are public.
Keep private material out of Git. Store local instructions and references in the ignored `.local/` directory.

[日本語](#日本語) · [English](#english)

## 日本語

### MacとVS Codeでの更新手順

VS Codeの「ターミナル」→「新しいターミナル」で、プロジェクト直下から**今の段階のコマンドだけ**を実行します。

| 段階 | コマンド | 対象 | 入力する内容 |
|---|---|---|---|
| 1. 自分で確認 | `./site local` | 今いる作業ブランチの保存済みファイル | なし |
| 2. メンバーに共有 | `./site preview` | 作業ブランチ → `preview` | 英語のコミット文、公開確認 |
| 3. 正式公開 | `./site production` | `preview` → `main` | 初回は公開用PRのタイトル、承認後はマージ文と公開確認 |

自分で編集するときは手順0から始めます。Codexに依頼した場合は、通常は手順1のサーバーが起動済みです。案内されたURLを開いてください。**公開のために自分で `preview` や `main` に切り替える必要はありません。**

Codexに次の段階を任せるときも、一度に一段階ずつ指示します。

- ローカル確認後の例　「ローカルで確認したので、提案したコミット文でプレビューに公開して」
- 承認依頼の例　「公開用PRを作成して。マージはまだしないで」
- 承認後の例　「公開用PRが承認されたので、本番公開して」

#### 初回の準備

VS Codeで「ファイル」→「フォルダーを開く」から `aspire-website` を選びます。
初めてこのMacで作業する場合は、先に `⌘⇧P` から「Git: Clone」を選び、
`https://github.com/UMCS-website/aspire-website.git` を指定して開きます。
GitHubへのサインインを求められたら、編集権限のあるアカウントを使います。

「ターミナル」→「新しいターミナル」で次のコマンドを実行します。
Git、Python 3.10以上、Node.jsが必要です。

```sh
git --version
python3 --version
node --version
git remote -v
git status -sb
```

`origin` が上記リポジトリを指し、ブランチ名の下に変更ファイルがないことを確認します。
変更がある場合はブランチを切り替えず、左側の「ソース管理」（`⌃⇧G`）で内容を確認し、
元の作業を先に保存・整理してください。「変更の破棄」は使いません。

#### 0. 新しい作業を始める

以下はTask 12の例です。ブランチ名は毎回、作業に合った未使用の名前に変えます。
この例では、ブランチ名は`task-12-publications`にしてある。
管理表で対象の原稿と確認状況を読み、レビューのために更新を止めていないか確認する

```sh
git fetch origin
git switch --no-track -c task-12-publications origin/preview
git status -sb
```

左下のブランチ名が作成した名前になっていることを確認します。
コマンドが失敗したときは、次の操作に進む前にエラーを確認します。

#### 1. ローカルで自分が確認する

Homeは `index.html`、研究は `research.html`、業績は `publications.html`、
メンバーは `members.html` です。見た目は `styles.css`、動作は `script.js` で調整します。
日英両方の文章とリンクを確認し、`⌘S` で保存します。

```sh
./site local
```

- [通常表示](http://127.0.0.1:8000/) と [プレビュー表示](http://127.0.0.1:8000/preview/) で確認します。研究ページなら [Research](http://127.0.0.1:8000/research.html) を開きます。どちらも手元の編集内容です。コミットや外部送信はありません。
- Chromeでは `⌘⌥I` で開発者ツールを開き、`⌘⇧M` でスマートフォン幅に切り替えます。日英切替、画像、リンク、折り返し、Tabキーでの移動を確認します。
- サーバーは起動時の内容を表示します。修正したら保存し、`Control+C` で停止して再実行します。ポート使用中なら `./site local --port 8001` も使えます。
- 確認が終わったら `Control+C` で停止するか、新しいターミナルで次の操作をします。リポジトリ直下は配信しません。

#### 2. 自分の確認後にプレビューを公開する

VS Codeの「ソース管理」で変更を確認し、今回の対象だけが残っている状態にします。**追跡中の変更は削除も含めてすべてコミット対象**です。新規ファイルも一覧と確認が表示されます。内部資料は `.local/` に置いてください。

```sh
./site preview
```

1. 現在の表示がローカル確認時から変わっていたら手順1に戻ります。新規ファイルの確認が出たら、すべて公開してよい場合だけ `y` と入力します。
2. 英語のコミット文を入力します。Codexが提示した案を貼り付けても構いません。例は `[Task 12] Add DOI links` です。
3. 公開先が `preview` であることを確認して `y` を入力します。確認でEnterだけを押すと中止します。
4. コミット、作業ブランチのpush、PR作成、チェック、マージ、Pages反映確認まで進みます。完了したら [共通プレビュー](https://umcs-website.github.io/aspire-website/preview/) を開きます。
5. メンバーに共通プレビューのURLを共有します。検索除外指定があっても誰でも閲覧できます。正式な公開承認は次の公開用PRに集めます。

#### 3. GitHubの公開用PRで承認を受けて本番公開する

**今回のタスク以外も含め、previewの未公開分がすべて対象です。** 手元の編集を整理し、プレビューへの反映を確認してから進みます。コミットIDの記録・入力は不要です。

```sh
./site production
```

1. **公開用PRを作成する。** 差分とコミット一覧を読み、英語のPRタイトルを入力します。Enterで既定値も使えます。`y` で `preview` → `main` のPRを作成し、URLを表示して停止します。既存の公開用PRがあればそのPRを使います。
2. **GitHubで承認を依頼する。** 公開用PRの「Reviewers」から、作成者以外の書き込み権限を持つメンバーに依頼します。レビュアーは共通プレビューと「Files changed」で全変更を確認し、「Review changes」→「Approve」→「Submit review」を選びます。タスク用PRの承認やコメントだけでは公開できません。
3. **承認後に同じ `./site production` を再実行する。** 最新の変更に有効な承認が1件以上あり、未解決の修正依頼がなければ英語のマージ文を入力します。EnterでPRタイトルを使えます。公開先が `main` であることを確認して `y` を入力すると、必須チェックと承認を再確認してマージし、配信を検証します。[正式サイト](https://umcs-website.github.io/aspire-website/) を確認し、管理表に公開用PRと結果を記録します。

レビュー中は `preview` の更新を止めます。修正が必要なら、最新の `origin/preview` から別の作業ブランチを作り、手順1・2を繰り返します。公開用PRの内容も更新されるため、同じPRで再度「Approve」を依頼します。古い承認や取り消された承認はコマンドが受け付けません。

#### 途中で止まった場合

- **認証**　このリポジトリのHTTPS形式の `origin` と、GitHubでpush・PR・Actionsにアクセスできる権限が必要です。Gitの認証情報を使用します。API用に環境変数 `GH_TOKEN` または `GITHUB_TOKEN` が設定されていればそちらを優先します。トークンはファイルやコミット文に書きません。
- **チェック失敗・承認待ち**　表示された[PR](https://github.com/UMCS-website/aspire-website/pulls)を開き、エラーやレビュー依頼を確認します。マージ前なら、問題解消後に同じ公開コマンドを再実行できます。既存PRを利用します。編集した場合はローカル確認からやり直します。
- **マージ済みで配信未確認**　[Actions](https://github.com/UMCS-website/aspire-website/actions)で「Check site」と「Pages」を確認します。マージは取り消されません。再度の公開操作をする前に、対象PRと配信先を確認してください。
- **次の作業**　元の作業ブランチに残るので、手順0の `git fetch origin` から始めます。常設の `main` と `preview` は削除しません。

#### 配信の仕組み

GitHub Actionsは両ブランチの最新版から一つの成果物を作ります。正式版はルート、プレビューは `/preview/` に配置します。リンクは相対パス、canonicalは正式URLを使います。生成したWeb資産だけを配信します。公開済みの変更を取り消す場合は、対象ブランチへの取り消し用PRを使います。

## English

### Updating the site on macOS with VS Code

Open **Terminal → New Terminal** in VS Code. Run only the command for your current stage from the repository root.

| Stage | Command | Source and destination | What to enter |
|---|---|---|---|
| 1. Check locally | `./site local` | Saved files on the current branch | Nothing |
| 2. Share with reviewers | `./site preview` | Working branch → `preview` | English commit message and confirmation |
| 3. Publish the release | `./site production` | `preview` → `main` | Release PR title, then merge message and confirmation after approval |

Start at step 0 when editing the site yourself. If Codex has already started the local server, open the URL it provided. **You can run all three commands from the working branch.**

Ask Codex to proceed one stage at a time. For example, after local review, say “I checked the local site. Publish to preview with the suggested commit message.” Next, say “Open the release PR and stop before merging.” After GitHub approval, say “The release PR is approved. Publish to production.”

#### First-time setup

In VS Code, choose **File → Open Folder** and select `aspire-website`. To get a fresh copy, press `⌘⇧P`, choose **Git: Clone**, enter `https://github.com/UMCS-website/aspire-website.git` and open the cloned folder. Sign in with a GitHub account that has write access when prompted.

You need Git, Python 3.10 or later and Node.js. Check your tools and repository in the terminal.

```sh
git --version
python3 --version
node --version
git remote -v
git status -sb
```

Check that `origin` points to the repository above. If files appear below the branch name, open **Source Control** (`⌃⇧G`) and inspect the changes. Save and organize existing work before switching branches. Avoid **Discard Changes**.

#### 0. Start a new task

Read the task, copy and review status in the tracker. Check that the team has not frozen the preview for review. The example below uses `task-12-publications` for Task 12. Choose an unused branch name for your own task.

```sh
git fetch origin
git switch --no-track -c task-12-publications origin/preview
git status -sb
```

Check the branch name in the lower-left corner of VS Code. Resolve any errors before continuing.

#### 1. Review your changes locally

Edit `index.html` for Home, `research.html` for Research, `publications.html` for Publications or `members.html` for Members. Use `styles.css` for layout and `script.js` for behaviour. Check both languages and save with `⌘S`.

```sh
./site local
```

- Open the [standard layout](http://127.0.0.1:8000/) and [preview layout](http://127.0.0.1:8000/preview/). For example, check the [Research page](http://127.0.0.1:8000/research.html). Both layouts use your saved files. This command makes no commit or remote update.
- In Chrome, press `⌘⌥I` to open developer tools and `⌘⇧M` to check a phone-sized viewport. Test the language switch, images, links, text wrapping and keyboard navigation with Tab.
- The server shows a snapshot. After editing, save, stop it with `Control+C` and run the command again. If port 8000 is in use, try `./site local --port 8001`.
- When finished, stop the server or open a second terminal. Serve only the generated site files. Keep the repository root private.

#### 2. Publish to preview after local review

Inspect the changes in **Source Control**. Keep only the files for this task. **The command includes all tracked changes, including deletions.** It also lists new files and asks for confirmation. Store private materials in `.local/`.

```sh
./site preview
```

1. If the site has changed since your local review, repeat step 1. When prompted about new files, type `y` only if all of them can be public.
2. Enter an English commit message, such as `[Task 12] Add DOI links`, or paste the suggestion from Codex.
3. Check that the destination is `preview` and type `y`. Pressing Enter alone at a confirmation prompt cancels the operation.
4. The command commits the changes, pushes the working branch, opens a pull request (PR), checks it, merges it and verifies Pages deployment. Open the [shared preview](https://umcs-website.github.io/aspire-website/preview/).
5. Share the preview URL with reviewers. Anyone can view it even though it requests exclusion from search engines. Collect formal approval on the release PR in step 3.

#### 3. Approve the release on GitHub and publish to production

**The release includes every unpublished change on preview, across all tasks.** Resolve uncommitted work and verify the shared preview first. You do not need to record or enter commit IDs.

```sh
./site production
```

1. **Open the release PR.** Check the diff and commit list. Enter an English PR title or press Enter for the default. Type `y` to create the `preview` → `main` PR. The command prints its URL and stops. If a release PR is already open, the command reuses it.
2. **Request approval on GitHub.** Under **Reviewers**, select a team member with write access other than the PR author. Ask them to inspect the shared preview and the entire **Files changed** tab, then select **Review changes → Approve → Submit review**. Comments and approvals on individual task PRs do not count.
3. **Run `./site production` again after approval.** The command requires at least one valid approval of the latest revision and no unresolved change requests. Enter an English merge message or press Enter to use the PR title. Check that the destination is `main` and type `y`. The command rechecks approvals and required checks, merges and verifies deployment. Inspect the [official site](https://umcs-website.github.io/aspire-website/) and record the release PR and outcome in the tracker.

Freeze preview updates during review. If revisions are needed, start a new branch from the latest `origin/preview` and repeat steps 1 and 2. The release PR updates automatically. Request fresh approval on that PR. The command rejects stale or dismissed approvals.

#### Troubleshooting

- **Authentication** — Use this repository’s HTTPS `origin` and a GitHub account with push, PR and Actions access. The API uses `GH_TOKEN` or `GITHUB_TOKEN` if set, then falls back to Git credentials. Never put tokens in files or commit messages.
- **Failed checks or pending approval** — Open the linked [PR](https://github.com/UMCS-website/aspire-website/pulls). Resolve the issue and rerun the same command if the PR is still open. It will reuse the existing PR. If you edited the site, repeat local review first.
- **Merged but deployment unverified** — Check the “Check site” and “Pages” runs under [Actions](https://github.com/UMCS-website/aspire-website/actions). The merge remains in place. Verify the release PR and live URL before trying another release.
- **Next task** — You are still on the working branch. Start again with `git fetch origin` in step 0. Keep both permanent branches, `main` and `preview`.

#### How deployment works

GitHub Actions builds one deployment from the latest versions of both branches. Production lives at the root and preview under `/preview/`. Use relative links and keep canonical URLs pointed at production. Only generated web assets are published. To undo a published change, open a revert PR against the affected branch.
