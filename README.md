# UMCS Website — Development and Maintenance Guide

[English](#english) | [日本語](#日本語)

## English

### 1. Purpose and structure

This repository hosts the official website of UMCS (formerly ASPIRE), an international collaborative research project. Two maintainers manage the static HTML, CSS and JavaScript website using GitHub Pages. The main files are `index.html`, `members.html`, `research.html`, `publications.html`, `styles.css`, `script.js`, `favicon.svg` and `images/`. Check the actual structure before making changes.

- Repository (transfer completed): https://github.com/UMCS-website/aspire-website
- Website (expected URL; not yet verified): https://umcs-website.github.io/aspire-website/
- [UMCS website To-Do Tracker](https://docs.google.com/spreadsheets/d/1zcUD4JZPe1DUPUQsH99F5IVlKm3OUUrAME__GEad1IU/edit?gid=0#gid=0)

### 2. Roles and responsibilities

- **Google Sheets:** project tasks, content, assignees, reviews, approvals, progress and decisions.
- **GitHub:** source code, branches, commits, pull requests (PRs) and merge history.
- **Maintainers:** implementation, technical checks and deployment. Normally, the other maintainer conducts the technical review.
- **Researchers:** review content, wording and design in a browser using a preview URL. No Git knowledge is required.
- **Codex:** assists with investigation, implementation and testing according to `AGENTS.md`.

### 3. Git workflow

Follow GitHub Flow. Keep `main` as the production branch; no permanent `develop` branch is needed. Normally create one branch per task, but closely related tasks may share a branch.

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
2. Check `git status` for uncommitted changes and create a task branch from the latest `main`.
3. Implement the changes using Codex or other tools.
4. Test locally using Live Server or equivalent, and inspect `git diff`.
5. Commit and push; verify that the preview has been generated.
6. Open a PR targeting `main` and include the preview URL.
7. Conduct technical and necessary content reviews. Address feedback on the same branch and push again.
8. Merge after obtaining the necessary approvals.
9. Verify the changes and functionality on the official website.
10. Update the tracker, remove unnecessary branches and previews, and update local `main`.

Example (run after confirming that there are no uncommitted changes):

```sh
git status
git switch main
git pull --ff-only origin main
git switch -c task-12-publications
```

### 5. Google Sheets and Git

Do not enforce a one-to-one mapping between tracker statuses and Git operations. There is no need to update the tracker after every commit or push. Link tasks to code changes using task IDs and PR URLs. The following statuses are illustrative, not instructions to change the existing tracker.

| Example status | Meaning |
|---|---|
| Waiting for content | Awaiting text or materials |
| Waiting for check | Awaiting confirmation of direction or content |
| To do | Not started |
| In progress | Implementation underway |
| Ready for review | Changes are available for stakeholders to review |
| Done | Required approvals, publication and post-publication checks completed |

### 6. Branch previews (planned feature)

Use GitHub Actions and GitHub Pages to provide branch-specific preview URLs within the same repository, preferably without external hosting services or additional repositories. This feature is not assumed to be implemented yet.

Expected URLs (not yet verified):

- Production: https://umcs-website.github.io/aspire-website/
- Preview: https://umcs-website.github.io/aspire-website/preview/task-12-publications/

#### Requirements

- Update the corresponding preview when an eligible branch is pushed.
- Maintain the production site from `main` and multiple previews simultaneously.
- Assemble a single deployment artifact containing production and all required previews, since a Pages deployment may replace the entire site. Prevent deployment conflicts.
- Remove obsolete previews when PRs close or branches are deleted.
- Allow reviewers to access previews using only a URL.
- Check preview labels, `noindex`, relative paths, navigation, images, canonical URLs and Open Graph metadata.
- `noindex` is not access control. Never include information that is not authorized for public access in previews.
- Include only necessary website assets in deployment artifacts; exclude `.local/`, internal materials, credentials and development notes.

#### Implementation

Use `chore-preview-deployment` as a candidate branch name. Investigate existing Pages settings, Actions, permissions and paths; design artifact retention, concurrency control and cleanup. Implement after maintainer approval and verify production impact and recovery procedures. Until previews are available, use screenshots or screen sharing for reviews rather than merging into `main` solely for review.

### 7. Using Codex

Normally use one chat per task. Keep `AGENTS.md` limited to persistent rules and consult this README and supporting materials only as needed.

Example prompts:

- “Review Task 12 and the existing code. Propose an implementation plan without editing anything yet.”
- “Proceed with that plan. Create a task branch from the latest main and implement it.”
- “Check the changes and functionality. Do not commit yet.”
- “Commit and push the changes, then open a PR.”
- “Address the review feedback on the same branch.”
- “Approval has been obtained. Merge the PR and verify the production website.”

A spreadsheet URL alone does not guarantee authenticated access from Codex. If access is unavailable, paste the relevant rows or save CSV copies in `.local/tracker/`. CSV files are snapshots and may be outdated. Consider read-only MCP or Google Sheets API integration if needed.

### 8. Organization and shared files

Where both maintainers share administrative responsibility, appoint multiple Organization owners. The repository has been transferred to `UMCS-website`. Check the local remote, Pages configuration and migration from the previous URL. Direct pushes to `main` should be prohibited, PRs required, two-factor authentication enabled and merged branches cleaned up, subject to team agreement.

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
- Decide the preview implementation and publication scope.
- Confirm Codex access to the tracker, existing statuses and approvers.
- Agree on shared procedures and whether internal links may be published.

This guide is a proposed workflow based on prior discussions, not a record of formal team approval or completed configuration.

---

## 日本語

### 1. 目的と構成
国際共同研究プロジェクトUMCS（旧ASPIRE）の公式サイトを2人の運用者で継続管理する。HTML、CSS、JavaScriptによる静的サイトをGitHub Pagesで公開する。主なファイルは index.html、members.html、research.html、publications.html、styles.css、script.js、favicon.svg、images/。実際の構成は作業時に確認する。

- Repository（移管済み）: https://github.com/UMCS-website/aspire-website
- Website（想定・未確認）: https://umcs-website.github.io/aspire-website/
- TODO: https://docs.google.com/spreadsheets/d/1zcUD4JZPe1DUPUQsH99F5IVlKm3OUUrAME__GEad1IU/edit?gid=0#gid=0

### 2. 役割分担
- Googleスプシ: プロジェクト全体のタスク、原稿、担当、確認・承認、進捗、決定事項。
- GitHub: コード、ブランチ、コミット、PR、統合履歴。
- 運用者: 実装、技術確認、公開作業。もう一人の運用者による技術レビューを基本とする。
- 研究者: プレビューサイトをブラウザで閲覧し、掲載内容・表現・デザインを確認する。Gitの知識は不要。
- Codex: AGENTS.mdに従って調査、実装、検証を支援する。

### 3. Git運用
GitHub Flowを採用する。mainは正式公開用とし、恒久的なdevelopは作らない。原則1タスク1ブランチだが、密接に関連するタスクはまとめてよい。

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
2. git statusで未コミット変更を確認し、最新mainから作業ブランチを作成する。
3. Codex等で実装する。
4. Live Server等でローカル確認し、git diffで変更範囲を確認する。
5. commit・pushし、プレビューの生成を確認する。
6. main向けPRを作成し、プレビューURLを記載する。
7. 技術レビューと必要なコンテンツレビューを行う。指摘は同じブランチで修正し、再pushする。
8. 必要な承認後にMergeする。
9. 正式公開サイトで反映と動作を確認する。
10. スプシの進捗を更新し、不要なブランチとプレビューを整理する。ローカルmainも更新する。

作業開始例（未コミット変更がないことを確認してから実行）:

```sh
git status
git switch main
git pull --ff-only origin main
git switch -c task-12-publications
```

### 5. スプシとGitの関係
StatusをGit操作と一対一対応させない。commitやpushのたびにスプシを更新する必要はない。タスクIDとPR URLで紐づける。以下は運用上の例であり、既存のStatusを変更する指示ではない。

| Statusの例 | 意味 |
|---|---|
| Waiting for content | 原稿・素材待ち |
| Waiting for check | 方針・内容確認待ち |
| To do | 未着手 |
| In progress | 実装中 |
| Ready for review | 関係者が変更結果を確認できる状態 |
| Done | 必要な承認、公開、公開後確認が完了 |

### 6. ブランチ別プレビュー（今後の導入仕様）
GitHub ActionsとGitHub Pagesで、同一リポジトリ内にブランチ別の公開URLを用意する。外部サービスや別リポジトリは原則不要とする。現時点では実装済みとはみなさない。

想定URL（移管後・未確認）:
- 正式: https://umcs-website.github.io/aspire-website/
- プレビュー: https://umcs-website.github.io/aspire-website/preview/task-12-publications/

#### 要求仕様
- 対象ブランチのpushで対応するプレビューを更新する。
- mainの正式サイトと複数のプレビューを同時に維持する。
- Pagesのデプロイはサイト全体を置換し得るため、正式サイトと必要なプレビューを含む成果物を一元的に組み立てる。デプロイ競合を防止する。
- PR終了・ブランチ削除時に不要なプレビューを整理する。
- レビュワーはURLだけで閲覧できる。
- プレビュー表示、noindex、相対パス、ナビゲーション、画像、canonical、OGPを確認する。
- noindexはアクセス制限ではない。公開不可の情報はプレビューにも載せない。
- 公開成果物は必要なWeb資産に限定し、.local/、内部資料、認証情報、開発用メモ等を除外する。

#### 導入手順
`chore-preview-deployment` を候補ブランチ名とする。既存のPages設定、Actions、権限、パス構成を調査し、成果物の保持・競合防止・削除方法を設計する。運用者の承認後に実装し、正式サイトへの影響と復旧方法を検証する。導入前はスクリーンショットや画面共有でレビューし、レビューのためだけにmainへ統合しない。

### 7. Codexの使い方
1タスクにつき1チャットを基本とする。AGENTS.mdは恒久ルールだけに絞り、本READMEや素材は必要時のみ参照する。

指示例:
- 「Task 12の内容と既存コードを確認し、実装方針を提案して。まだ編集しないで」
- 「その方針で最新mainから作業ブランチを作成し、実装して」
- 「変更内容と動作を確認して。まだcommitしないで」
- 「commit・pushして、PRを作成して」
- 「レビュー指摘を同じブランチで修正して」
- 「承認済みなのでmergeし、正式サイトを確認して」

スプシURLだけでCodexが認証・閲覧できるとは限らない。アクセスできなければ該当行を貼り付けるか、CSVを .local/tracker/ に保存する。CSVは取得時点のコピーであり、最新性に注意する。必要になればMCPやSheets APIによる読み取り連携を検討する。

### 8. Organizationと共有ファイル
2人の共同管理責任者がいる場合はOrganizationのOwnerを複数設定する方針。リポジトリは `UMCS-website` へ移管済み。ローカルremote、Pages公開設定、旧URLからの移行状況を確認する。mainの直接push禁止、PR経由、2FA、統合済みブランチの整理を推奨する。設定は合意後に実施する。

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
- プレビュー機能の実装方式と公開範囲。
- スプシへのCodexのアクセス方法、既存Status、承認者。
- 共通運用ルールおよび内部リンクの公開可否。

本READMEはこれまでの議論に基づく運用案であり、チームの正式合意や設定済みの状態を示すものではない。
