# UMCS website

[Official site](https://umcs-website.github.io/aspire-website/) · [Shared preview](https://umcs-website.github.io/aspire-website/preview/)

The bilingual site uses static HTML, CSS and JavaScript. Both URLs are public.
Keep private material out of Git. Store local instructions and references in the ignored `.local/` directory.

## Development

Create a branch from the latest `preview` and open a pull request into `preview`.
Release reviewed changes through an approved PR from `preview` into `main`.
Use relative links and keep canonical URLs pointed at production.

To check the current working tree in both layouts, run the following from the repository root with Python 3.10+ and Node.js.

```sh
node --check script.js
python3 scripts/build_site.py . . _site
python3 -m http.server 8000 --bind 127.0.0.1 --directory _site
```

Use a fresh output directory for each build. Visit `/` and `/preview/` on the local server.
Only serve generated files. Never serve the repository root.

## 公開と確認

正式サイトは `main`、共通プレビューは `preview` の内容を使います。
プレビューには識別表示と検索除外指定があります。URLを知っている人は誰でも閲覧できます。
内部資料や管理表の参照先は各自の `.local/` に保存します。

GitHub Actions の Pages ワークフローは、main 更新時と preview のチェック成功後に
両ブランチの最新版を取得し、両サイトを一つの成果物として公開します。
HTMLや画像の追加時はビルド対象とリンクを確認してください。
失敗時は直前の正常な公開を維持し、原因を修正してから main の Pages ワークフローを手動実行します。
公開済みの変更を取り消す場合は該当ブランチに取り消し用PRを作成します。
