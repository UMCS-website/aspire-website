# AGENTS.md

## Project
- UMCS（旧ASPIRE）の公式Webサイト。HTML / CSS / JavaScript、GitHub Pagesで運用する。
- Repository: https://github.com/UMCS-website/aspire-website
- Website（想定・未確認）: https://umcs-website.github.io/aspire-website/
- Organization `UMCS-website` への移管済み。作業時に実際のremoteとPages公開設定を確認する。
- 詳細な運用ルールは `DEVELOPMENT.md` を必要に応じて参照する。

## Task management
- TODO・進捗・承認状況の正本は [UMCS website To-Do Tracker](https://docs.google.com/spreadsheets/d/1zcUD4JZPe1DUPUQsH99F5IVlKm3OUUrAME__GEad1IU/edit?gid=0#gid=0) とする。
- 指定されたタスクIDに関連する行、素材、決定事項のみ参照する。アクセスできない場合はユーザーに該当情報を求める。推測しない。
- スプシのStatusとGitの工程を一対一対応させる必要はない。無断で進捗・承認状況を更新しない。

## Git workflow
- mainは正式公開用。main上で直接開発しない。恒久的なdevelopは設けない。
- 作業前に現在のブランチ、git status、最新のmainとの差分を確認する。既存の未コミット変更を保護する。
- 最新のmainを基点に、独立してレビューできる変更単位でブランチを作る。
- 命名: `task-12-publications`（IDは原則2桁、英小文字・ハイフン）。関連タスクは `task-05-06-research-page`、IDなしは `fix-broken-links` など。
- コミットとPRは英語。タスクIDがあれば `[Task 12] Add DOI links` のように含める。
- mainへの統合はPR経由。必要なレビュー・承認後にMergeする。
- ブランチ別プレビューでレビューする方針。未導入の場合は `DEVELOPMENT.md` の要求仕様を参照し、公開設定を無断で変更しない。

## Implementation
- 既存の構成・デザインを尊重し、依頼範囲のみ変更する。不要な依存関係や大規模なリファクタリングを避ける。
- PC・スマートフォン表示、アクセシビリティ、リンク、画像、JS、正式サイトとプレビューのパスを確認する。
- 研究内容、氏名、所属、論文、助成情報などを捏造・推測しない。未承認の内容を正式公開しない。
- 機密情報・認証情報・公開不可の資料をcommitまたは公開しない。

## Permissions
- 依頼範囲内の調査・編集・ローカル検証は実施してよい。
- ブランチ作成・切替、pull、commit、push、PR作成・更新、merge、ブランチ削除、公開設定・Actions変更、スプシ更新は明示的な指示または承認を得る。同じ指示について再確認は不要。
- force push、reset --hard、clean、履歴書換え、既存変更の破棄を独断で行わない。

## Reporting
- 日本語で、対象タスク、現在のブランチ、変更内容、検証結果、未確認事項、次の操作を簡潔に報告する。
- 実装・push・レビュー・merge・公開の完了を区別する。未実施の操作を完了と報告しない。
