# UMCS Website — Development and Maintenance Guide

[English](#english) | [日本語](#日本語)

## English

### 1. Purpose and structure

This repository hosts the official website of UMCS (formerly ASPIRE), an international collaborative research project. Two maintainers manage the static HTML, CSS and JavaScript website using GitHub Pages. The main files are `index.html`, `members.html`, `research.html`, `publications.html`, `styles.css`, `script.js`, `favicon.svg` and `images/`. Check the actual structure before making changes.

- Repository (transfer completed): https://github.com/UMCS-website/aspire-website
- Website (URL provided by maintainer): https://umcs-website.github.io/aspire-website/
- [UMCS website To-Do Tracker](https://docs.google.com/spreadsheets/d/1zcUD4JZPe1DUPUQsH99F5IVlKm3OUUrAME__GEad1IU/edit?gid=0#gid=0)

### 2. Roles and responsibilities

- **Google Sheets:** project tasks, content, assignees, reviews, approvals, progress and decisions.
- **GitHub:** source code, branches, commits, pull requests (PRs) and merge history.
- **Maintainers:** implementation, technical checks and deployment. Normally, the other maintainer conducts the technical review.
- **Researchers:** review content, wording and design in a browser using a preview URL. No Git knowledge is required.
- **Codex:** assists with investigation, implementation and testing according to `AGENTS.md`.

### 3. Git workflow

Keep `main` for production and `preview` for integration and stakeholder review. Create task branches from the latest `preview`; merge task PRs into `preview` and release PRs from `preview` into `main`. Closely related tasks may share a branch. No additional permanent develop branch is needed.

| Item | Example |
|---|---|
| Branch | `task-12-publications` |
| Multiple tasks | `task-05-06-research-page` |
| No task ID | `fix-broken-links` |
| Commit | `[Task 12] Add DOI links` |
| PR | `[Task 12] Improve Publications & Outputs page` |

Use two-digit task IDs where applicable, and English for branch names, commit messages and PRs. Include the purpose, changes, test results, preview URL and review points in each PR. A PR is a request and discussion space for integrating changes; merging actually integrates them. Draft PRs may be opened during development.

### 4. Standard development workflow

1. Check the task, materials and approval status in Google Sheets.
2. Check `git status` and create a task branch from the latest `preview`.
3. Implement and test locally; inspect `git diff`.
4. Commit, push and open a task PR targeting `preview`. Conduct technical review and address feedback on the task branch.
5. Merge the task PR and verify the shared preview deployment. Record the task PR in the tracker.
6. Group changes intended for the same release. Freeze the review scope and record the preview commit SHA; share the common URL with stakeholders.
7. Address feedback through task PRs into `preview`. Recheck affected approvals after changes. Do not release unapproved changes; defer or remove them from the release scope through reviewed changes.
8. Once all included changes are approved, open a release PR from `preview` to `main`. Confirm the reviewed commit and merge after required approval.
9. Verify production deployment, update the tracker, clean up merged task branches and synchronize `preview` with `main` as needed. Keep both permanent branches. Do not squash or rebase release PRs if that would complicate branch synchronization; prefer a merge commit where permitted.

Example (after checking for uncommitted changes; assumes `preview` already exists):

```sh
git status
git fetch origin
git switch preview
git pull --ff-only origin preview
git switch -c task-12-publications
```

For emergency fixes to `main`, use a reviewed PR and synchronize the fix back into `preview` before the next release.

### 5. Google Sheets and Git

Do not enforce a one-to-one mapping between tracker statuses and Git operations. There is no need to update the tracker after every commit or push. Link tasks to code changes using task IDs and PR URLs. The following statuses are illustrative, not instructions to change the existing tracker.

| Example status | Meaning |
|---|---|
| Waiting for content | Awaiting text or materials |
| Waiting for check | Awaiting confirmation of direction or content |
| To do | Not started |
| In progress | Implementation underway |
| Ready for review | Changes are integrated into preview and available for stakeholder review; implementation is not production release |
| Done | Required approvals, publication and post-publication checks completed |

### 6. Shared preview (planned feature)

Use GitHub Actions and GitHub Pages in the same repository, without additional hosting or repositories. The preview is not assumed to be implemented yet.

- Production (`main`): https://umcs-website.github.io/aspire-website/
- Shared preview (`preview`, planned): https://umcs-website.github.io/aspire-website/preview/

#### Requirements

- Update the shared preview on changes to `preview` and production on changes to `main`. Do not create task-specific URLs.
- Assemble one deployment artifact from both branches, with production at the root and preview under `preview/`. Serialize deployments and use current branch revisions so neither site is lost or rolled back by concurrent runs.
- Show a preview label and apply `noindex`; verify relative paths, navigation, images, canonical URLs and Open Graph metadata. `noindex` is not access control; never publish confidential content.
- Include only website assets; exclude `.local/`, credentials and internal development notes.
- Keep the common URL stable. No per-task preview cleanup is needed.

#### Implementation

Investigate existing Pages settings, Actions, permissions and paths. Bootstrap `preview` from `main` with maintainer approval. Use `chore-preview-deployment` for infrastructure changes, with an approved PR to `main` where necessary to establish the workflow; synchronize those changes into `preview`. Verify both sites, concurrent updates and recovery before relying on the feature. Until then, use local screenshots or screen sharing, not production merges solely for review.

### 7. Using Codex

Normally use one chat per task. Keep `AGENTS.md` limited to persistent rules and consult this README and supporting materials only as needed.

Example prompts:

- “Review Task 12 and the existing code. Propose an implementation plan without editing anything yet.”
- “Proceed with that plan. Create a task branch from the latest preview and implement it.”
- “Check the changes and functionality. Do not commit yet.”
- “Commit and push the changes, then open a PR targeting preview.”
- “Address the review feedback on the same branch.”
- “All release changes have been approved. Open the preview-to-main release PR and verify production after the authorized merge.”

A spreadsheet URL alone does not guarantee authenticated access from Codex. If access is unavailable, paste the relevant rows or save CSV copies in `.local/tracker/`. CSV files are snapshots and may be outdated. Consider read-only MCP or Google Sheets API integration if needed.

### 8. Organization and shared files

Where both maintainers share administrative responsibility, appoint multiple Organization owners. The repository has been transferred to `UMCS-website`. Check the local remote, Pages configuration and migration from the previous URL. Direct pushes to `main` are prohibited by the current PR rule; equivalent protection for `preview` is recommended. Direct pushes to permanent branches should be prohibited, PRs required, two-factor authentication enabled and merged branches cleaned up, subject to team agreement.

`AGENTS.md` and `README.md` are candidates for shared documentation. In a public repository, these files are publicly visible. Keep them local until publication of the spreadsheet URL and internal procedures has been approved. Store personal materials in `.local/` and exclude untracked files using `.git/info/exclude`:

```gitignore
/AGENTS.md
/README.md
/.local/
```

Once sharing is approved, remove the exclusions for the two Markdown files and commit them. A shared `.local/` exclusion may be added to `.gitignore`. Exclusion rules do not affect already tracked files. Ensure excluded files are also omitted from Pages deployment artifacts.

### 9. Outstanding decisions and checks

- Confirm the production Pages URL, publication status and migration from the previous URL.
- Check current Pages settings, Actions, branch protection and permissions.
- Implement the agreed shared-preview approach; confirm deployment and publication scope.
- Confirm Codex access to the tracker, existing statuses and approvers.
- Agree on shared procedures and whether internal links may be published.

This guide is a proposed workflow based on prior discussions, not a record of formal team approval or completed configuration.

---

## 日本語

### 1. 目的と構成
国際共同研究プロジェクトUMCS（旧ASPIRE）の公式サイトを2人の運用者で継続管理する。HTML、CSS、JavaScriptによる静的サイトをGitHub Pagesで公開する。主なファイルは index.html、members.html、research.html、publications.html、styles.css、script.js、favicon.svg、images/。実際の構成は作業時に確認する。

- Repository（移管済み）: https://github.com/UMCS-website/aspire-website
- Website（運用者提示URL）: https://umcs-website.github.io/aspire-website/
- TODO: https://docs.google.com/spreadsheets/d/1zcUD4JZPe1DUPUQsH99F5IVlKm3OUUrAME__GEad1IU/edit?gid=0#gid=0

### 2. 役割分担
- Googleスプシ: プロジェクト全体のタスク、原稿、担当、確認・承認、進捗、決定事項。
- GitHub: コード、ブランチ、コミット、PR、統合履歴。
- 運用者: 実装、技術確認、公開作業。もう一人の運用者による技術レビューを基本とする。
- 研究者: プレビューサイトをブラウザで閲覧し、掲載内容・表現・デザインを確認する。Gitの知識は不要。
- Codex: AGENTS.mdに従って調査、実装、検証を支援する。

### 3. Git運用
mainは正式公開用、previewは統合・レビュー用とする。最新previewから作業ブランチを作り、個別PRはpreviewへ、公開用PRはpreviewからmainへ統合する。原則1タスク1ブランチだが、関連タスクはまとめてよい。別途developは設けない。

| 対象 | 例 |
|---|---|
| ブランチ | task-12-publications |
| 複数タスク | task-05-06-research-page |
| IDなし | fix-broken-links |
| コミット | [Task 12] Add DOI links |
| PR | [Task 12] Improve Publications & Outputs page |

IDは原則2桁。ブランチ名、コミット、PRは英語。PRには目的、変更内容、確認結果、プレビューURL、確認事項を記載する。PRは統合の申請・議論の場であり、Mergeは実際の統合操作。Draft PRは開発途中でも作成できる。

### 4. 標準ワークフロー
1. スプシでタスク、素材、承認状況を確認する。
2. git statusで未コミット変更を確認し、最新previewから作業ブランチを作成する。
3. 実装し、Live Server等でローカル確認、git diffで差分を確認する。
4. commit・pushし、preview向けの個別PRを作成する。技術レビューの指摘は作業ブランチで修正する。
5. 個別PRをMergeし、共通プレビューへの反映を確認する。スプシにPRを紐づける。
6. 同時公開予定の変更をまとめ、レビュー対象を固定してpreviewのコミットSHAを記録し、関係者に共通URLを共有する。
7. 指摘はpreview向けPRで修正し、影響する承認を再確認する。未承認の変更は公開せず、レビューを経て公開対象から外すか延期する。
8. 全対象の承認後、previewからmainへの公開用PRを作成し、レビュー済みコミットを確認して必要な承認後にMergeする。
9. 正式サイトへの反映を確認し、スプシを更新、統合済み作業ブランチを整理する。必要に応じてpreviewをmainと同期する。常設2ブランチは削除しない。公開用PRは同期を容易にするため、許可されていればMerge commit方式を優先する。

作業開始例（未コミット変更がないこと、previewが作成済みであることを確認）:

```sh
git status
git fetch origin
git switch preview
git pull --ff-only origin preview
git switch -c task-12-publications
```

mainへの緊急修正もPRを経由し、次回公開前にpreviewへ同期する。

### 5. スプシとGitの関係
StatusをGit操作と一対一対応させない。commitやpushのたびにスプシを更新する必要はない。タスクIDとPR URLで紐づける。以下は運用上の例であり、既存のStatusを変更する指示ではない。

| Statusの例 | 意味 |
|---|---|
| Waiting for content | 原稿・素材待ち |
| Waiting for check | 方針・内容確認待ち |
| To do | 未着手 |
| In progress | 実装中 |
| Ready for review | previewで関係者が確認できる状態（実装完了と正式公開は別） |
| Done | 必要な承認、公開、公開後確認が完了 |

### 6. 共通プレビュー（今後の導入仕様）
GitHub ActionsとGitHub Pagesで同一リポジトリ内に共通プレビューを設ける。外部サービスや別リポジトリは不要とする。現時点では実装済みとはみなさない。

- 正式（main）: https://umcs-website.github.io/aspire-website/
- 共通プレビュー（preview、導入予定）: https://umcs-website.github.io/aspire-website/preview/

#### 要求仕様
- previewの更新で共通プレビュー、mainの更新で正式サイトを更新する。タスク別URLは作らない。
- 両ブランチから正式サイトをルート、プレビューをpreview/に配置した単一の公開成果物を作る。デプロイを直列化し、最新のブランチを取得して競合による消失・巻き戻りを防ぐ。
- プレビュー表示、noindex、相対パス、ナビゲーション、画像、canonical、OGPを確認する。noindexはアクセス制限ではないため、公開不可情報は載せない。
- 公開成果物は必要なWeb資産に限定し、.local/、認証情報、内部メモを除外する。
- 共通URLは固定し、タスク別プレビューの削除管理は行わない。

#### 導入手順
既存Pages設定、Actions、権限、パスを調査する。運用者の承認後、mainからpreviewを初期作成する。基盤整備は `chore-preview-deployment` を候補とし、必要に応じてmain向けの承認済みPRで先にワークフローを導入し、previewにも同期する。両サイト、同時更新、復旧方法を検証する。導入前はスクリーンショットや画面共有でレビューし、レビュー目的だけでmainへ統合しない。

### 7. Codexの使い方
1タスクにつき1チャットを基本とする。AGENTS.mdは恒久ルールだけに絞り、本READMEや素材は必要時のみ参照する。

指示例:
- 「Task 12の内容と既存コードを確認し、実装方針を提案して。まだ編集しないで」
- 「その方針で最新previewから作業ブランチを作成し、実装して」
- 「変更内容と動作を確認して。まだcommitしないで」
- 「commit・pushして、preview向けPRを作成して」
- 「レビュー指摘を同じブランチで修正して」
- 「公開対象は全て承認済み。previewからmainへの公開用PRを作成し、許可されたMerge後に正式サイトを確認して」

スプシURLだけでCodexが認証・閲覧できるとは限らない。アクセスできなければ該当行を貼り付けるか、CSVを .local/tracker/ に保存する。CSVは取得時点のコピーであり、最新性に注意する。必要になればMCPやSheets APIによる読み取り連携を検討する。

### 8. Organizationと共有ファイル
2人の共同管理責任者がいる場合はOrganizationのOwnerを複数設定する方針。リポジトリは `UMCS-website` へ移管済み。ローカルremote、Pages公開設定、旧URLからの移行状況を確認する。mainは既にPR必須ルールが有効。previewにも同様の保護を推奨する。2FA、統合済み作業ブランチの整理を推奨する。設定は合意後に実施する。

AGENTS.mdとREADME.mdは共通ルールとして共有する候補。ただしPublicリポジトリではファイル自体も公開される。スプシURLや内部運用情報を公開してよいか確認するまではローカルに置く。個人資料は .local/ に置き、未追跡ファイルを .git/info/exclude で除外する。

```gitignore
/AGENTS.md
/README.md
/.local/
```

共有が承認された場合は上記2つのmdの除外を解除してcommitする。共同の .local/ 除外は .gitignore に設定してもよい。既に追跡されたファイルはexcludeだけでは除外されない。Git管理外でもPagesの成果物に混入しないよう注意する。

### 9. 未確定事項
- 移管後の正式Pages URLと公開状況、旧URLからの移行状況。
- 現在のPages設定、Actions、ブランチ保護、権限。
- 合意した共通プレビュー方式の実装・公開範囲の確認。
- スプシへのCodexのアクセス方法、既存Status、承認者。
- 共通運用ルールおよび内部リンクの公開可否。

本READMEはこれまでの議論に基づく運用案であり、チームの正式合意や設定済みの状態を示すものではない。
