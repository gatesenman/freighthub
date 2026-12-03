# FreightHub

[English](README.md) · [简体中文](README.zh-CN.md) · **繁體中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

FreightHub — 貨代詢價與運價工作檯（Web + 瀏覽器擴展）

**20261102** · 貨代詢價與運價工作檯：包含 Web 應用和瀏覽器擴展，用於查詢、比價、賬戶與審計。

*詢價查詢 / Quote query*

*賬戶 / Accounts*

*審計記錄 / Audit log*

*擴展側欄結果 / Extension side panel results*

- Web / 桌面詢價介面：查詢、賬戶、匯入預覽。
- 瀏覽器擴展：側欄展示實時結果、歷史、快捷桌面入口與選項頁。
- 核心服務在 `freight-hub/`，擴展在 `freight-hub-extension/`，Web 在 `freight-hub-web/`。

- Python（核心服務）
- Web 前端 + 瀏覽器擴展

源碼在倉庫根目錄。請先閱讀 `freight-hub/README.md` 與根目錄附近的說明文件，按其中步驟安裝依賴並啓動服務與前端。本倉庫不包含安裝包，也不包含任何密鑰或憑據。

```bash
cd freight-hub
```

- [核心服務](freight-hub/README.md)
- [Web](freight-hub-web/README.md)
- [瀏覽器擴展](freight-hub-extension/README.md)
- [說明](說明-先看我.md)

歡迎通過 Issue 和 Pull Request 參與，詳見 [CONTRIBUTING.md](CONTRIBUTING.md)。安全問題請按 [SECURITY.md](SECURITY.md) 私下報告。參與時請遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

本專案使用 MIT 授權條款。詳見 [LICENSE](LICENSE) 檔案。

## 介面截圖

![詢價查詢](freight-hub-web/screenshots/desktop-query-1280x800.png)

*詢價查詢*

![賬戶](freight-hub-web/screenshots/desktop-accounts-1280x800.png)

*賬戶*

![審計記錄](freight-hub-web/screenshots/live-audit-1280x800.png)

*審計記錄*

![擴展側欄結果](freight-hub-extension/screenshots/panel-all-results-420x760.png)

*擴展側欄結果*

## 功能特色

- Web / 桌面詢價介面：查詢、賬戶、匯入預覽。
- 瀏覽器擴展：側欄展示實時結果、歷史、快捷桌面入口與選項頁。
- 核心服務在 `freight-hub/`，擴展在 `freight-hub-extension/`，Web 在 `freight-hub-web/`。

## 執行環境

- Python（核心服務）
- Web 前端 + 瀏覽器擴展

## 安裝

源碼在倉庫根目錄。請先閱讀 `freight-hub/README.md` 與根目錄附近的說明文件，按其中步驟安裝依賴並啓動服務與前端。本倉庫不包含安裝包，也不包含任何密鑰或憑據。

```bash
cd freight-hub

## 技術棧

- Python（核心服務）
- Web 前端 + 瀏覽器擴展

## 貢獻

歡迎透過 Issue 和 Pull Request 參與，詳見 [CONTRIBUTING.md](CONTRIBUTING.md)。安全問題請按 [SECURITY.md](SECURITY.md) 私下回報。參與時請遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

## 安全性

請透過 [GitHub Security Advisories](https://github.com/gatesenman/freighthub/security/advisories/new) 私下回報安全漏洞，不要在公開 Issue 中回報。詳見 [SECURITY.md](SECURITY.md)。

## 授權條款

本專案使用 MIT 授權條款。詳見 [LICENSE](LICENSE) 檔案。
