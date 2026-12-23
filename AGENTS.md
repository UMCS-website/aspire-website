# UMCS website

[日本語](#日本語) · [English](#english)

## 日本語

### 作業前

- `.local/operations.md` があれば日本語版の関連箇所を読む。手動操作とコマンドはルートの `README.md` を参照する。
- タスク管理表の参照先は `.local/tracker.md`。指定IDの最新行・関連素材・決定事項を読み取り専用で取得する。情報不足や矛盾があれば該当タスクを停止して報告し、独立したタスクは続ける。管理表の更新は人間のみが行う。
- ブランチ、作業ツリー、remote、Pages設定を確認し、既存の編集を保護する。新規タスクは最新の `origin/preview` から作業ブランチを作る。例は `task-12-publications`。同じ依頼の修正は公開前の作業ブランチで続ける。

### 公開の段階

1. **通常の実装依頼はローカル確認まで。** 実装、差分確認、検証後に作業ブランチで `./site local` を起動し、変更ページのローカルURLを伝える。本人が表示を確認するまで止める。自動でステージ、commit、push、PR作成、マージ、外部公開をしない。「調査のみ」などの制限を優先する。
2. **プレビューは本人のローカル確認と明示的な公開指示の後だけ。** `./site preview` で対象ファイルを確認し、英語のコミット文を入力する。作業ブランチから `preview` へのPR、チェックと承認、マージ、Pages反映を確認し、共通プレビューとタスクPRのURLを伝える。レビュー凍結中は許可なく更新しない。ここで止める。
3. **公開用PRの作成と本番公開を区別する。** 明示的な作成依頼で `./site production` を使い、`preview` → `main` のPRのURLを伝えて停止する。既存PRがあれば再利用し、作成依頼だけでマージしない。
4. **本番公開は別途の明示的な指示後に限る。** 公開用PRの最新の全変更に対し、作成者以外の書き込み権限を持つ人が1人以上GitHubで「Approve」し、未解決の修正依頼がないことを確認する。再度 `./site production` を使い、必須チェック、マージ、配信を確認する。変更後は再承認を求める。コミットIDの記録や入力を利用者に求めない。緊急修正は `preview` にも同期する。

### 検証と報告

- **編集作業後は毎回、コピーして使える英語のコミットメッセージ案を必ず提示する。** 変更内容を短い命令形で書く。IDがあれば `[Task 12] Add DOI links` のように含める。コミットとPRは英語にする。
- 既存デザインを尊重し、不要な依存や大規模な改修を避ける。PC・スマートフォン、アクセシビリティ、リンク、画像、JS、両サイトのパスを確認する。研究内容や個人情報を推測しない。
- 設定変更・基盤整備には別途明示的な許可が必要。履歴書き換え、破壊的な操作、保護ルールの回避は禁止。内部資料・認証情報はGitにも公開成果物にも含めない。
- タスク別にブランチ、変更、検証結果、未確認事項、次の操作を日本語で報告する。ローカル確認・プレビュー・正式公開のどこまで進んだかを区別し、PRのURL、承認状況、配信結果は確認できた範囲で記載する。

## English

### Before starting

- Read the relevant Japanese sections of `.local/operations.md` if available. See the root `README.md` for manual steps and commands.
- Find the tracker reference in `.local/tracker.md`. Read only the current rows, materials and decisions for the requested IDs. Stop and report any task with missing or conflicting information. Continue independent tasks. Only people may update the tracker.
- Check the branch, working tree, remote and Pages settings. Preserve existing edits. Start each new task from the latest `origin/preview` on a branch such as `task-12-publications`. Continue revisions on the same working branch until it is merged.

### Publication stages

1. **Stop at local review by default.** Implement the changes, inspect the diff, run checks, then run `./site local` on the working branch. Share the local URL of each changed page and wait for the maintainer to inspect it. Do not automatically stage, commit, push, open PRs, merge or publish. Respect narrower requests such as investigation only.
2. **Publish to preview only after the maintainer has checked the local result and explicitly requested publication.** Use `./site preview`, check the files and enter an English commit message. Verify the PR from the working branch into `preview`, required checks and approvals, the merge and the Pages deployment. Share the preview and task PR URLs, then stop. Do not change a frozen review without permission.
3. **Separate release PR creation from publication.** On explicit request, use `./site production` to open the `preview` → `main` PR. Share its URL and stop. Reuse an existing PR. A request to open a PR does not authorize merging.
4. **Production requires a separate explicit request.** Require approval of the entire current revision on the GitHub release PR by at least one human with write access other than the author. Resolve outstanding change requests first. Run `./site production` again and verify required checks, merge and deployment. Request fresh approval after changes. Do not ask the user to record or enter commit IDs. Synchronize emergency fixes back to `preview`.

### Verification and reporting

- **After every edit, suggest a copyable English commit message.** Use a short imperative sentence and include the task ID when available, for example `[Task 12] Add DOI links`. Write commits and PRs in English.
- Respect the existing design. Avoid unnecessary dependencies and large refactors. Check desktop and mobile layouts, accessibility, links, images, JavaScript and both site paths. Never guess research details or personal information.
- Obtain separate explicit authorization for settings and infrastructure changes. Do not rewrite history, perform destructive operations or bypass protections. Keep internal materials and credentials out of Git and published files.
- Report in Japanese for each task. Include the branch, changes, test results, outstanding checks and next steps. Distinguish local review, preview and production. Report verified PR links, review status and deployment results.
