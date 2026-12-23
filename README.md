# UMCS website

[Official site](https://umcs-website.github.io/aspire-website/) · [Shared preview](https://umcs-website.github.io/aspire-website/preview/)

The bilingual site uses static HTML, CSS and JavaScript. Both URLs are public.
Keep private material out of Git. Store local instructions and references in the ignored `.local/` directory.

## MacとVS Codeでの更新手順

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

### 初回の準備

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

### 0. 新しい作業を始める

管理表で対象の原稿と確認状況を読み、レビューのために更新を止めていないか確認します。
以下はTask 12の例です。ブランチ名は毎回、作業に合った未使用の名前に変えます。

```sh
git fetch origin
git switch --no-track -c task-12-publications origin/preview
git status -sb
```

左下のブランチ名が作成した名前になっていることを確認します。
コマンドが失敗したときは、次の操作に進む前にエラーを確認します。

### 1. ローカルで自分が確認する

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

### 2. 自分の確認後にプレビューを公開する

VS Codeの「ソース管理」で変更を確認し、今回の対象だけが残っている状態にします。**追跡中の変更は削除も含めてすべてコミット対象**です。新規ファイルも一覧と確認が表示されます。内部資料は `.local/` に置いてください。

```sh
./site preview
```

1. 現在の表示がローカル確認時から変わっていたら手順1に戻ります。新規ファイルの確認が出たら、すべて公開してよい場合だけ `y` と入力します。
2. 英語のコミット文を入力します。Codexが提示した案を貼り付けても構いません。例は `[Task 12] Add DOI links` です。
3. 公開先が `preview` であることを確認して `y` を入力します。確認でEnterだけを押すと中止します。
4. コミット、作業ブランチのpush、PR作成、チェック、マージ、Pages反映確認まで進みます。完了したら [共通プレビュー](https://umcs-website.github.io/aspire-website/preview/) を開きます。
5. **表示された確認対象SHAをURLとセットで記録**し、メンバーに共有します。プレビューは検索除外指定があっても誰でも閲覧できます。レビュー中は変更を止めます。修正が必要なら最新の `origin/preview` から別名の作業ブランチを作り、新しいSHAで再確認します。

### 3. メンバーの承認後に本番公開する

**今回のタスク以外も含め、previewの未公開分がすべて対象です。** 全件の承認を確認し、手順2で記録したSHAを用意します。未コミットの編集があるときは先に整理します。

```sh
./site production
```

1. 表示された差分とコミット一覧を読み、レビュー時に記録したSHAを貼り付けます。最新の `origin/preview` と一致しなければ停止します。新しい内容を再確認して承認を取り直してください。
2. 英語のマージ文を入力します。例は `Release reviewed research updates` です。本番用に同じ変更を再コミットする必要はありません。
3. 全件承認済みの場合だけ `y` と入力します。`preview` から `main` への公開用PRを通してマージし、配信結果を確認します。[正式サイト](https://umcs-website.github.io/aspire-website/) を開いて確認し、管理表を更新します。

### 途中で止まった場合

- **認証**　このリポジトリのHTTPS形式の `origin` と、GitHubでpush・PR・Actionsにアクセスできる権限が必要です。Gitの認証情報を使用します。API用に環境変数 `GH_TOKEN` または `GITHUB_TOKEN` が設定されていればそちらを優先します。トークンはファイルやコミット文に書きません。
- **チェック失敗・承認待ち**　表示された[PR](https://github.com/UMCS-website/aspire-website/pulls)を開き、エラーやレビュー依頼を確認します。マージ前なら、問題解消後に同じ公開コマンドを再実行できます。既存PRを利用します。編集した場合はローカル確認からやり直します。
- **マージ済みで配信未確認**　[Actions](https://github.com/UMCS-website/aspire-website/actions)で「Check site」と「Pages」を確認します。マージは取り消されません。再度の公開操作をする前に、対象のSHAと配信先を確認してください。
- **次の作業**　元の作業ブランチに残るので、手順0の `git fetch origin` から始めます。常設の `main` と `preview` は削除しません。

### 配信の仕組み

GitHub Actionsは両ブランチの最新版から一つの成果物を作ります。正式版はルート、プレビューは `/preview/` に配置します。リンクは相対パス、canonicalは正式URLを使います。生成したWeb資産だけを配信します。公開済みの変更を取り消す場合は、対象ブランチへの取り消し用PRを使います。
