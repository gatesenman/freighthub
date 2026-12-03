# FreightHub

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · **日本語** · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

Web アプリとブラウザ拡張を持つ貨物見積作業台

**20261102** · フォワーダー向け運賃と照会の作業台：見積、比較、口座、監査記録のためのウェブアプリとブラウザ拡張です。

*照会検索 / Quote query*

*口座 / Accounts*

*監査記録 / Audit log*

*拡張サイドパネルの結果 / Extension side panel results*

- ウェブ / デスクトップの照会 UI：照会、口座、取り込みプレビュー。
- ブラウザ拡張：ライブ結果、履歴、デスクトップのショートカット操作、オプションページ。
- 中核サービスは `freight-hub/`、拡張は `freight-hub-extension/`、ウェブアプリは `freight-hub-web/`。

- Python（中核サービス）
- Web フロントエンド + ブラウザ拡張

ソースはリポジトリのルートにあります。依存関係の導入とサービスおよび UI の起動は `freight-hub/README.md`（および並ぶメモ）に従ってください。本リポジトリにインストーラーや認証情報は含まれません。

```bash
cd freight-hub
```

## スクリーンショット

![見積照会](freight-hub-web/screenshots/desktop-query-1280x800.png)

*見積照会*

![アカウント](freight-hub-web/screenshots/desktop-accounts-1280x800.png)

*アカウント*

![監査ログ](freight-hub-web/screenshots/live-audit-1280x800.png)

*監査ログ*

![拡張サイドパネルの結果](freight-hub-extension/screenshots/panel-all-results-420x760.png)

*拡張サイドパネルの結果*

## 機能

- Web / デスクトップ照会 UI：クエリ、アカウント、インポートプレビュー。
- ブラウザ拡張：ライブ結果、履歴、デスクトップのクイック操作、オプションページ。
- 中核サービスは `freight-hub/`、拡張は `freight-hub-extension/`、Web アプリは `freight-hub-web/`。

## 動作環境

- Python（コアサービス）
- Web フロントエンド + ブラウザ拡張

## インストール

ソースはリポジトリのルートにあります。依存関係の導入とサービス / UI の起動は `freight-hub/README.md`（および隣接の注記）に従ってください。本リポジトリにインストーラーや資格情報は含まれません。

```bash
cd freight-hub

## 技術スタック

- Python（中核サービス）
- Web フロントエンド + ブラウザ拡張

## 貢献

Issue とプルリクエストを歓迎します。詳細は [CONTRIBUTING.md](CONTRIBUTING.md) を参照してください。 [SECURITY.md](SECURITY.md) がある場合は、その手順に従ってセキュリティ問題を非公開で報告し、参加時は [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) を守ってください。

## ライセンス

このリポジトリには LICENSE ファイルがなく、ライセンスは未指定です。
