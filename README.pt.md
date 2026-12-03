# FreightHub

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Português** · [Русский](README.ru.md)

Bancada de cotações de frete com uma aplicação Web e uma extensão de navegador

**20261102** · Uma bancada de taxas e consultas de transitário: uma aplicação web mais uma extensão de navegador para cotações, comparação, contas e rasto de auditoria.

*Consulta de cotações / Quote query*

*Contas / Accounts*

*Registo de auditoria / Audit log*

*Resultados do painel lateral da extensão / Extension side panel results*

- Interface de consulta web / de ambiente de trabalho: consultas, contas e pré-visualização de importação.
- Extensão de navegador: resultados em direto, histórico, ações rápidas de ambiente de trabalho e uma página de opções.
- Serviço central em `freight-hub/`, extensão em `freight-hub-extension/`, aplicação web em `freight-hub-web/`.

- Python (serviço central)
- Front-end web + extensão de navegador

O código está na raiz do repositório. Siga `freight-hub/README.md` (e as notas irmãs) para instalar dependências e iniciar o serviço e a interface. Este repositório não inclui instaladores nem credenciais.

```bash
cd freight-hub
```

## Capturas de ecrã

![Consulta de cotação](freight-hub-web/screenshots/desktop-query-1280x800.png)

*Consulta de cotação*

![Contas](freight-hub-web/screenshots/desktop-accounts-1280x800.png)

*Contas*

![Registo de auditoria](freight-hub-web/screenshots/live-audit-1280x800.png)

*Registo de auditoria*

![Resultados do painel lateral](freight-hub-extension/screenshots/panel-all-results-420x760.png)

*Resultados do painel lateral*

## Funcionalidades

- IU de consulta Web / ambiente de trabalho: consultas, contas e pré-visualização de importação.
- Extensão de navegador: resultados em direto, histórico, ações rápidas de ambiente de trabalho e uma página de opções.
- Serviço central em `freight-hub/`, extensão em `freight-hub-extension/`, aplicação web em `freight-hub-web/`.

## Requisitos

- Python (serviços principais)
- Front-end Web + extensão de navegador

## Instalação

O código está na raiz do repositório. Siga `freight-hub/README.md` (e as notas irmãs) para instalar dependências e iniciar o serviço e a IU. Este repositório não inclui instaladores nem credenciais.

```bash
cd freight-hub

## Stack tecnológica

- Python (serviço central)
- Front-end web + extensão de navegador

## Contribuir

Issues e pull requests são bem-vindos. Consulte [CONTRIBUTING.md](CONTRIBUTING.md). Se existir [SECURITY.md](SECURITY.md), reporte problemas de segurança em privado conforme esse ficheiro, e siga [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) ao participar.

## Licença

Este repositório não inclui um ficheiro LICENSE, pelo que a licença não está especificada.
