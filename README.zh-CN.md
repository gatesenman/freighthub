# FreightHub

[English](README.md) · **简体中文** · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

FreightHub — 货代询价与运价工作台（Web + 浏览器扩展）

**20261102** · 货代询价与运价工作台：包含 Web 应用和浏览器扩展，用于查询、比价、账户与审计。

*询价查询 / Quote query*

*账户 / Accounts*

*审计记录 / Audit log*

*扩展侧栏结果 / Extension side panel results*

- Web / 桌面询价界面：查询、账户、导入预览。
- 浏览器扩展：侧栏展示实时结果、历史、快捷桌面入口与选项页。
- 核心服务在 `freight-hub/`，扩展在 `freight-hub-extension/`，Web 在 `freight-hub-web/`。

- Python（核心服务）
- Web 前端 + 浏览器扩展

源码在仓库根目录。请先阅读 `freight-hub/README.md` 与根目录附近的说明文件，按其中步骤安装依赖并启动服务与前端。本仓库不包含安装包，也不包含任何密钥或凭据。

```bash
cd freight-hub
```

- [核心服务](freight-hub/README.md)
- [Web](freight-hub-web/README.md)
- [浏览器扩展](freight-hub-extension/README.md)
- [说明](说明-先看我.md)

欢迎通过 Issue 和 Pull Request 参与，详见 [CONTRIBUTING.md](CONTRIBUTING.md)。安全问题请按 [SECURITY.md](SECURITY.md) 私下报告。参与时请遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

本项目使用 MIT 许可证。详见 [LICENSE](LICENSE) 文件。

## 界面截图

![询价查询](freight-hub-web/screenshots/desktop-query-1280x800.png)

*询价查询*

![账户](freight-hub-web/screenshots/desktop-accounts-1280x800.png)

*账户*

![审计记录](freight-hub-web/screenshots/live-audit-1280x800.png)

*审计记录*

![扩展侧栏结果](freight-hub-extension/screenshots/panel-all-results-420x760.png)

*扩展侧栏结果*

## 功能特性

- Web / 桌面询价界面：查询、账户、导入预览。
- 浏览器扩展：侧栏展示实时结果、历史、快捷桌面入口与选项页。
- 核心服务在 `freight-hub/`，扩展在 `freight-hub-extension/`，Web 在 `freight-hub-web/`。

## 运行环境

- Python（核心服务）
- Web 前端 + 浏览器扩展

## 安装

源码在仓库根目录。请先阅读 `freight-hub/README.md` 与根目录附近的说明文件，按其中步骤安装依赖并启动服务与前端。本仓库不包含安装包，也不包含任何密钥或凭据。

```bash
cd freight-hub

## 技术栈

- Python（核心服务）
- Web 前端 + 浏览器扩展

## 贡献

欢迎通过 Issue 和 Pull Request 参与，详见 [CONTRIBUTING.md](CONTRIBUTING.md)。安全问题请按 [SECURITY.md](SECURITY.md) 私下报告。参与时请遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

## 安全

请通过 [GitHub Security Advisories](https://github.com/gatesenman/freighthub/security/advisories/new) 私下报告安全漏洞，不要在公开 Issue 中报告。详见 [SECURITY.md](SECURITY.md)。

## 许可证

本项目使用 MIT 许可证。详见 [LICENSE](LICENSE) 文件。
