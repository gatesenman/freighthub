# FreightHub

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · **Français** · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

Banc de travail de devis de fret avec une application Web et une extension de navigateur

**20261102** · Un atelier de tarifs et de demandes de transit : une application web plus une extension de navigateur pour devis, comparaison, comptes et pistes d'audit.

*Recherche de devis / Quote query*

*Comptes / Accounts*

*Journal d'audit / Audit log*

*Résultats du volet latéral de l'extension / Extension side panel results*

- Interface de demande web / de bureau : requêtes, comptes et aperçu d'importation.
- Extension de navigateur : résultats en direct, historique, actions rapides de bureau et une page d'options.
- Service central dans `freight-hub/`, extension dans `freight-hub-extension/`, application web dans `freight-hub-web/`.

- Python (service central)
- Front-end web + extension de navigateur

Les sources sont à la racine du dépôt. Suivez `freight-hub/README.md` (et les notes sœurs) pour installer les dépendances et démarrer le service et l'interface. Ce dépôt ne contient pas d'installeurs ni d'identifiants.

```bash
cd freight-hub
```

## Captures d'écran

![Requête de devis](freight-hub-web/screenshots/desktop-query-1280x800.png)

*Requête de devis*

![Comptes](freight-hub-web/screenshots/desktop-accounts-1280x800.png)

*Comptes*

![Journal d'audit](freight-hub-web/screenshots/live-audit-1280x800.png)

*Journal d'audit*

![Résultats du panneau latéral](freight-hub-extension/screenshots/panel-all-results-420x760.png)

*Résultats du panneau latéral*

## Fonctionnalités

- IU d'interrogation Web / bureau : requêtes, comptes et aperçu d'import.
- Extension de navigateur : résultats en direct, historique, actions rapides de bureau et une page d'options.
- Service central dans `freight-hub/`, extension dans `freight-hub-extension/`, application web dans `freight-hub-web/`.

## Prérequis

- Python (services principaux)
- Front-end Web + extension de navigateur

## Installation

Les sources sont à la racine du dépôt. Suivez `freight-hub/README.md` (et les notes voisines) pour installer les dépendances et démarrer le service et l'IU. Ce dépôt ne contient ni installeurs ni identifiants.

```bash
cd freight-hub

## Pile technique

- Python (service central)
- Front-end web + extension de navigateur

## Contribution

Les issues et les pull requests sont les bienvenues. Voir [CONTRIBUTING.md](CONTRIBUTING.md). Si [SECURITY.md](SECURITY.md) existe, signalez les problèmes de sécurité en privé selon ce document, et respectez [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) lorsque vous participez.

## Licence

Ce dépôt n'inclut pas de fichier LICENSE ; la licence n'est donc pas spécifiée.
