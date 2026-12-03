# FreightHub

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Español** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

Banco de trabajo de cotización de fletes con una aplicación web y una extensión de navegador

**20261102** · Un banco de trabajo de tarifas e consultas de transitario: una aplicación web más una extensión de navegador para presupuestos, comparación, cuentas y pistas de auditoría.

*Consulta de presupuestos / Quote query*

*Cuentas / Accounts*

*Registro de auditoría / Audit log*

*Resultados del panel lateral de la extensión / Extension side panel results*

- Interfaz de consulta web / de escritorio: consultas, cuentas y vista previa de importación.
- Extensión de navegador: resultados en vivo, historial, acciones rápidas de escritorio y una página de opciones.
- Servicio central en `freight-hub/`, extensión en `freight-hub-extension/`, aplicación web en `freight-hub-web/`.

- Python (servicio central)
- Front-end web + extensión de navegador

El código está en la raíz del repositorio. Siga `freight-hub/README.md` (y las notas hermanas) para instalar dependencias e iniciar el servicio y la interfaz. Este repositorio no incluye instaladores ni credenciales.

```bash
cd freight-hub
```

## Capturas de pantalla

![Consulta de cotización](freight-hub-web/screenshots/desktop-query-1280x800.png)

*Consulta de cotización*

![Cuentas](freight-hub-web/screenshots/desktop-accounts-1280x800.png)

*Cuentas*

![Registro de auditoría](freight-hub-web/screenshots/live-audit-1280x800.png)

*Registro de auditoría*

![Resultados del panel lateral](freight-hub-extension/screenshots/panel-all-results-420x760.png)

*Resultados del panel lateral*

## Funciones

- IU de consulta web / escritorio: consultas, cuentas y vista previa de importación.
- Extensión del navegador: resultados en vivo, historial, acciones rápidas de escritorio y una página de opciones.
- Servicio central en `freight-hub/`, extensión en `freight-hub-extension/`, aplicación web en `freight-hub-web/`.

## Requisitos

- Python (servicios principales)
- Front-end web + extensión de navegador

## Instalación

El código está en la raíz del repositorio. Siga `freight-hub/README.md` (y las notas hermanas) para instalar dependencias e iniciar el servicio y la IU. Este repositorio no incluye instaladores ni credenciales.

```bash
cd freight-hub

## Stack tecnológico

- Python (servicio central)
- Front-end web + extensión de navegador

## Contribuir

Se aceptan incidencias y solicitudes de incorporación. Consulte [CONTRIBUTING.md](CONTRIBUTING.md). Si existe [SECURITY.md](SECURITY.md), informe los problemas de seguridad en privado según ese documento, y siga [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) al participar.

## Licencia

Este repositorio no incluye un archivo LICENSE, por lo que la licencia no está especificada.
