# FreightHub

**English** · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

Freight quoting workbench with a web app and browser extension

**20261102** · A freight-forwarding rate and inquiry workbench: a web app plus a browser extension for quotes, comparison, accounts, and audit trails.

*询价查询 / Quote query*

*账户 / Accounts*

*审计记录 / Audit log*

*扩展侧栏结果 / Extension side panel results*

- Web / desktop inquiry UI: queries, accounts, and import preview.
- Browser extension: live results, history, quick desktop actions, and an options page.
- Core service in `freight-hub/`, extension in `freight-hub-extension/`, web app in `freight-hub-web/`.

- Python (core service)
- Web front end + browser extension

Source is at the repository root. Follow `freight-hub/README.md` (and the sibling notes) to install dependencies and start the service and UI. This repository does not include installers or credentials.

```bash
cd freight-hub
```

## Screenshots

![Quote query](freight-hub-web/screenshots/desktop-query-1280x800.png)

*Quote query*

![Accounts](freight-hub-web/screenshots/desktop-accounts-1280x800.png)

*Accounts*

![Audit log](freight-hub-web/screenshots/live-audit-1280x800.png)

*Audit log*

![Extension side panel results](freight-hub-extension/screenshots/panel-all-results-420x760.png)

*Extension side panel results*

## Features

- Web / desktop inquiry UI: queries, accounts, and import preview.
- Browser extension: live results, history, quick desktop actions, and an options page.
- Core service in `freight-hub/`, extension in `freight-hub-extension/`, web app in `freight-hub-web/`.

## Requirements

- Python (core services)
- Web front end + browser extension

## Installation

Source is at the repository root. Follow `freight-hub/README.md` (and the sibling notes) to install dependencies and start the service and UI. This repository does not include installers or credentials.

```bash
cd freight-hub

## Tech stack

- Python (core service)
- Web front end + browser extension

## Contributing

Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Please report security issues privately as described in [SECURITY.md](SECURITY.md), and follow [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) when participating.

## Security

Please report vulnerabilities privately via [GitHub Security Advisories](https://github.com/gatesenman/freighthub/security/advisories/new). Do not open public issues for security reports. See [SECURITY.md](SECURITY.md).

## License

This project is licensed under the MIT license. See the [LICENSE](LICENSE) file for details.
