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
| 3. 正式公開 | `./site production` | 承認済みの `preview` → `main` | 確認済みSHA、英語のマージ文、公開確認 |

自分で編集するときは手順0から始めます。Codexに依頼した場合は、通常は手順1のサーバーが起動済みです。案内されたURLを開いてください。**公開のために自分で `preview` や `main` に切り替える必要はありません。**

Codexに次の段階を任せるときも、一度に一段階ずつ指示します。

- ローカル確認後の例　「ローカルで確認したので、提案したコミット文でプレビューに公開して」
- メンバー確認後の例　「SHA `<記録したSHA>` の全変更が承認されたので、本番公開して」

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
5. **表示された確認対象SHAをURLとセットで記録**し、メンバーに共有します。プレビューは検索除外指定があっても誰でも閲覧できます。レビュー中は変更を止めます。修正が必要なら最新の `origin/preview` から別名の作業ブランチを作り、新しいSHAで再確認します。

#### 3. メンバーの承認後に本番公開する

**今回のタスク以外も含め、previewの未公開分がすべて対象です。** 全件の承認を確認し、手順2で記録したSHAを用意します。未コミットの編集があるときは先に整理します。

```sh
./site production
```

1. 表示された差分とコミット一覧を読み、レビュー時に記録したSHAを貼り付けます。最新の `origin/preview` と一致しなければ停止します。新しい内容を再確認して承認を取り直してください。
2. 英語のマージ文を入力します。例は `Release reviewed research updates` です。本番用に同じ変更を再コミットする必要はありません。
3. 全件承認済みの場合だけ `y` と入力します。`preview` から `main` への公開用PRを通してマージし、配信結果を確認します。[正式サイト](https://umcs-website.github.io/aspire-website/) を開いて確認し、管理表を更新します。

#### 途中で止まった場合

- **認証**　このリポジトリのHTTPS形式の `origin` と、GitHubでpush・PR・Actionsにアクセスできる権限が必要です。Gitの認証情報を使用します。API用に環境変数 `GH_TOKEN` または `GITHUB_TOKEN` が設定されていればそちらを優先します。トークンはファイルやコミット文に書きません。
- **チェック失敗・承認待ち**　表示された[PR](https://github.com/UMCS-website/aspire-website/pulls)を開き、エラーやレビュー依頼を確認します。マージ前なら、問題解消後に同じ公開コマンドを再実行できます。既存PRを利用します。編集した場合はローカル確認からやり直します。
- **マージ済みで配信未確認**　[Actions](https://github.com/UMCS-website/aspire-website/actions)で「Check site」と「Pages」を確認します。マージは取り消されません。再度の公開操作をする前に、対象のSHAと配信先を確認してください。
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
| 3. Publish the release | `./site production` | Approved `preview` → `main` | Reviewed SHA, English merge message and confirmation |

Start at step 0 when editing the site yourself. If Codex has already started the local server, open the URL it provided. **You can run all three commands from the working branch.**

Ask Codex to proceed one stage at a time. For example, after local review, say “I checked the local site. Publish to preview with the suggested commit message.” After member approval, say “All changes at SHA `<reviewed SHA>` are approved. Publish that version to production.”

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
5. **Record the displayed commit SHA together with the URL** and share them with reviewers. Anyone can view the preview even though it requests exclusion from search engines. Freeze changes during review. For revisions after merging, create a new branch from the latest `origin/preview` and request review of the new SHA.

#### 3. Publish to production after member approval

**The release includes every unpublished change on preview, across all tasks.** Confirm approval of the entire release, have the SHA recorded in step 2 ready and resolve any uncommitted work first.

```sh
./site production
```

1. Check the displayed changes and commits. Paste the reviewed SHA. If it differs from the latest `origin/preview`, the command stops. Review the new version and obtain approval again.
2. Enter an English merge message, such as `Release reviewed research updates`. No second commit of the same edits is needed.
3. Type `y` only after approval of all changes. The command merges a release PR from `preview` into `main` and verifies deployment. Check the [official site](https://umcs-website.github.io/aspire-website/) and update the tracker manually.

#### Troubleshooting

- **Authentication** — Use this repository’s HTTPS `origin` and a GitHub account with push, PR and Actions access. The API uses `GH_TOKEN` or `GITHUB_TOKEN` if set, then falls back to Git credentials. Never put tokens in files or commit messages.
- **Failed checks or pending approval** — Open the linked [PR](https://github.com/UMCS-website/aspire-website/pulls). Resolve the issue and rerun the same command if the PR is still open. It will reuse the existing PR. If you edited the site, repeat local review first.
- **Merged but deployment unverified** — Check the “Check site” and “Pages” runs under [Actions](https://github.com/UMCS-website/aspire-website/actions). The merge remains in place. Verify the SHA and live URL before trying another release.
- **Next task** — You are still on the working branch. Start again with `git fetch origin` in step 0. Keep both permanent branches, `main` and `preview`.

#### How deployment works

GitHub Actions builds one deployment from the latest versions of both branches. Production lives at the root and preview under `/preview/`. Use relative links and keep canonical URLs pointed at production. Only generated web assets are published. To undo a published change, open a revert PR against the affected branch.
