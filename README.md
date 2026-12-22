# UMCS website

[Official site](https://umcs-website.github.io/aspire-website/) · [Shared preview](https://umcs-website.github.io/aspire-website/preview/)

The bilingual site uses static HTML, CSS and JavaScript. Both URLs are public.
Keep private material out of Git. Store local instructions and references in the ignored `.local/` directory.

## Development

Create a branch from the latest `preview` and open a pull request into `preview`.
Release reviewed changes through an approved PR from `preview` into `main`.
Use relative links and keep canonical URLs pointed at production.

See the steps below for local testing with Python 3.10+ and Node.js.

## 公開と確認

正式サイトは `main`、共通プレビューは `preview` の内容を使います。
プレビューには識別表示と検索除外指定があります。URLを知っている人は誰でも閲覧できます。
内部資料や管理表の参照先は各自の `.local/` に保存します。

GitHub Actions の Pages ワークフローは、main 更新時と preview のチェック成功後に
両ブランチの最新版を取得し、両サイトを一つの成果物として公開します。
HTMLや画像の追加時はビルド対象とリンクを確認してください。
失敗時は直前の正常な公開を維持し、原因を修正してから main の Pages ワークフローを手動実行します。
公開済みの変更を取り消す場合は該当ブランチに取り消し用PRを作成します。

## MacとVS Codeで手動更新する手順

普段の作業は手順1〜5で完了です。**個別の変更は `preview` 宛てにします。**
手順6は、正式公開の承認がそろったときだけ行います。

### 1. プロジェクトを開く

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

### 2. 最新のpreviewから作業ブランチを作る

管理表で対象の原稿と確認状況を読み、レビューのために更新を止めていないか確認します。
以下はTask 12の例です。ブランチ名は毎回、作業に合った未使用の名前に変えます。

```sh
git fetch origin
git switch --no-track -c task-12-publications origin/preview
git status -sb
```

左下のブランチ名が作成した名前になっていることを確認します。
コマンドが失敗したときは、次の操作に進む前にエラーを確認します。

### 3. 編集してMac上で確認する

Homeは `index.html`、研究は `research.html`、業績は `publications.html`、
メンバーは `members.html` です。見た目は `styles.css`、動作は `script.js` で調整します。
日英両方の文章とリンクを確認し、`⌘S` で保存します。

次のブロックを実行します。編集後に再確認するときは `Control+C` でサーバーを止め、
ブロック全体を再実行します。毎回新しい一時フォルダに生成します。

```sh
tmpdir="$(mktemp -d)" &&
node --check script.js &&
python3 scripts/build_site.py . . "$tmpdir/site" &&
python3 -m http.server 8000 --bind 127.0.0.1 --directory "$tmpdir/site"
```

- [通常表示](http://127.0.0.1:8000/) と [プレビュー表示](http://127.0.0.1:8000/preview/) をブラウザで開きます。どちらも手元の編集内容です。公開中のサイトには影響しません。
- Chromeでは `⌘⌥I` で開発者ツールを開き、`⌘⇧M` でスマートフォン幅に切り替えます。日英切替、画像、リンク、折り返し、Tabキーでの移動を確認します。
- 確認後はターミナルで `Control+C` を押します。内部資料を含むリポジトリ直下を配信しないでください。

### 4. 変更を記録し、作業ブランチを送信する

「ソース管理」で各ファイルをクリックして差分を読み、対象ファイルの横の「＋」だけを押します。
「ステージされている変更」に不要なファイルや内部資料がないことを確認します。
次の例のコミット文はタスクに合わせて英語で書き換えます。

```sh
git diff --cached --check
git diff --cached --stat
```

エラーがなく、対象ファイルだけが表示されたら次を実行します。

```sh
git commit -m "[Task 12] Add DOI links"
git push -u origin HEAD
```

### 5. GitHubでプレビューに反映する

1. [Pull requests](https://github.com/UMCS-website/aspire-website/pulls) →「New pull request」で **base を preview、compare を作業ブランチ** にします。初期選択が main の場合は必ず変更します。
2. 差分を確認し、英語でタスクID、変更内容、テスト結果、共通プレビューURL、確認してほしい点を書き「Create pull request」を押します。
3. 「Check site」の成功と必要なレビューを確認し、「Merge pull request」→「Confirm merge」を押します。失敗時は同じブランチで修正し、手順3〜4を繰り返します。既存PRが更新されます。
4. [Actions](https://github.com/UMCS-website/aspire-website/actions) でマージ後の「Check site」と続く「Pages」の成功を確認します。「Pages」の実行概要で `preview` のSHAがマージ後のコミットと一致することを確認し、[共通プレビュー](https://umcs-website.github.io/aspire-website/preview/) を開きます。
5. 管理表にPRと確認対象のSHAを記録し、関係者に共通URLを共有します。レビュー中は対象を固定し、修正が入ったら新しいSHAで再確認します。

### 6. 正式公開の承認がそろった場合のみ

**この操作ではpreviewに含まれる未公開の変更がすべて正式サイトに反映されます。**
全件の承認を確認し、`git fetch origin` の後に `git rev-parse origin/preview` を実行します。
記録したSHAと異なる場合や未承認の差分がある場合は公開を止めます。

GitHubで **base を main、compare を preview** にした公開用PRを作ります。
「Files changed」と最新SHAを再確認し、必須チェックと承認後にマージします。
「Pages」の成功と[正式サイト](https://umcs-website.github.io/aspire-website/)への反映を確認し、
管理表に結果を記録します。常設の `main` と `preview` は削除しません。
