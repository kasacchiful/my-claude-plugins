# My Claude Plugins

A [Claude Code](https://docs.anthropic.com/en/docs/claude-code) plugin marketplace providing custom skills for enhanced workflows.

## Plugins

### fetch-spa

Fetches rendered content from JavaScript-heavy Single Page Applications (SPAs) using a headless browser.
Use this when the built-in `WebFetch` tool fails to retrieve content from JS-rendered pages (e.g., X/Twitter, React/Vue/Angular apps).

**Features:**

- Headless browser rendering via [shot-scraper](https://github.com/simonw/shot-scraper) (Playwright)
- Configurable wait time for slow-loading pages
- CSS selector support for extracting specific elements
- Authentication support for login-required sites
- Site-specific optimized selectors (X/Twitter, etc.)

## Installation

Add this marketplace to Claude Code:

```bash
claude plugin marketplace add https://github.com/kasacchiful/my-claude-plugins
```

Then open Claude Code, run `/plugins`, and install `fetch-spa` from the marketplace.

### Prerequisites

- [uv](https://docs.astral.sh/uv/) - Python dependencies are managed automatically via PEP 723 inline script metadata.
  Playwright browsers are installed on first run.

## Usage

Once installed, the `fetch-spa` skill is available as a slash command in Claude Code:

```
/fetch-spa <URL>
```

### Options

| Option | Description | Default |
|---|---|---|
| `--wait <ms>` | Wait time for JS rendering | `3000` |
| `--selector <css>` | CSS selector to extract a specific element | `body` |
| `--auth <path>` | Path to an auth.json file for authenticated sites | - |

### Examples

```bash
# Basic fetch
/fetch-spa https://example.com

# X/Twitter post
/fetch-spa https://x.com/user/status/123 --selector "article" --wait 5000

# Authenticated site
/fetch-spa https://example.com/dashboard --auth ~/auth.json
```

### Authentication Setup

For sites that require login, create an auth session first:

```bash
uv run --with shot-scraper shot-scraper auth "https://x.com/login" ~/x-auth.json
```

This opens a browser window for manual login. After login, press Enter to save the session.

## Repository Structure

```
.claude-plugin/
  marketplace.json   # Marketplace definition
  plugin.json        # Plugin metadata
skills/
  fetch-spa/
    SKILL.md         # Skill definition (shown to Claude Code)
    scripts/
      fetch_spa.py   # Headless browser fetch script
```

## License

MIT

---

## 日本語版 / Japanese

### 概要

[Claude Code](https://docs.anthropic.com/en/docs/claude-code) 用のプラグインマーケットプレイスです。カスタムスキルを提供し、ワークフローを拡張します。

### プラグイン一覧

#### fetch-spa

ヘッドレスブラウザを使用して、JavaScript で描画される SPA（Single Page Application）からコンテンツを取得するスキルです。
Claude Code 組み込みの `WebFetch` ツールでは取得できない JS レンダリングページ（X/Twitter、React/Vue/Angular アプリなど）に対して使用します。

**主な機能:**

- [shot-scraper](https://github.com/simonw/shot-scraper)（Playwright）によるヘッドレスブラウザレンダリング
- JS 読み込み待機時間の設定が可能
- CSS セレクタによる特定要素の抽出
- ログインが必要なサイト向けの認証サポート
- サイト別の最適化セレクタ（X/Twitter 等）

### インストール

Claude Code にマーケットプレイスを追加します:

```bash
claude plugin marketplace add https://github.com/kasacchiful/my-claude-plugins
```

その後、Claude Code を起動して `/plugins` を実行し、マーケットプレイスから `fetch-spa` をインストールしてください。

#### 前提条件

- [uv](https://docs.astral.sh/uv/) — Python の依存関係は PEP 723 インラインスクリプトメタデータにより自動管理されます。
  Playwright のブラウザは初回実行時に自動インストールされます。

### 使い方

インストール後、Claude Code 内でスラッシュコマンドとして利用できます:

```
/fetch-spa <URL>
```

#### オプション

| オプション | 説明 | デフォルト値 |
|---|---|---|
| `--wait <ms>` | JS レンダリングの待機時間（ミリ秒） | `3000` |
| `--selector <css>` | 抽出対象の CSS セレクタ | `body` |
| `--auth <path>` | 認証情報ファイル（auth.json）のパス | - |

#### 使用例

```bash
# 基本的な取得
/fetch-spa https://example.com

# X/Twitter の投稿を取得
/fetch-spa https://x.com/user/status/123 --selector "article" --wait 5000

# 認証が必要なサイト
/fetch-spa https://example.com/dashboard --auth ~/auth.json
```

#### 認証の設定

ログインが必要なサイトの場合、事前に認証セッションを作成します:

```bash
uv run --with shot-scraper shot-scraper auth "https://x.com/login" ~/x-auth.json
```

ブラウザが開くので手動でログインし、完了後に Enter キーを押してセッションを保存します。

### リポジトリ構成

```
.claude-plugin/
  marketplace.json   # マーケットプレイス定義
  plugin.json        # プラグインメタデータ
skills/
  fetch-spa/
    SKILL.md         # スキル定義（Claude Code が参照）
    scripts/
      fetch_spa.py   # ヘッドレスブラウザ取得スクリプト
```

### ライセンス

MIT
