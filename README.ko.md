# FreightHub

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · **한국어** · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

웹 앱과 브라우저 확장을 갖춘 화물 견적 작업대

**20261102** · 운송 주선 요율과 문의 작업대: 견적, 비교, 계정, 감사 추적을 위한 웹 앱과 브라우저 확장입니다.

*견적 조회 / Quote query*

*계정 / Accounts*

*감사 기록 / Audit log*

*확장 사이드 패널 결과 / Extension side panel results*

- 웹 / 데스크톱 문의 UI: 조회, 계정, 가져오기 미리보기.
- 브라우저 확장: 실시간 결과, 기록, 빠른 데스크톱 동작, 옵션 페이지.
- 핵심 서비스는 `freight-hub/`, 확장은 `freight-hub-extension/`, 웹 앱은 `freight-hub-web/`입니다.

- Python(핵심 서비스)
- 웹 프론트엔드 + 브라우저 확장

소스는 저장소 루트에 있습니다. 의존성 설치와 서비스 및 UI 시작은 `freight-hub/README.md`(및 옆의 메모)를 따르세요. 이 저장소에는 설치 프로그램이나 자격 증명이 포함되지 않습니다.

```bash
cd freight-hub
```

## 스크린샷

![견적 조회](freight-hub-web/screenshots/desktop-query-1280x800.png)

*견적 조회*

![계정](freight-hub-web/screenshots/desktop-accounts-1280x800.png)

*계정*

![감사 로그](freight-hub-web/screenshots/live-audit-1280x800.png)

*감사 로그*

![확장 사이드 패널 결과](freight-hub-extension/screenshots/panel-all-results-420x760.png)

*확장 사이드 패널 결과*

## 기능

- 웹 / 데스크톱 조회 UI: 질의, 계정, 가져오기 미리보기.
- 브라우저 확장: 실시간 결과, 이력, 데스크톱 빠른 동작, 옵션 페이지.
- 핵심 서비스는 `freight-hub/`, 확장은 `freight-hub-extension/`, 웹 앱은 `freight-hub-web/`.

## 요구 사항

- Python(핵심 서비스)
- 웹 프론트엔드 + 브라우저 확장

## 설치

소스는 저장소 루트에 있습니다. 종속성 설치와 서비스 및 UI 시작은 `freight-hub/README.md`(및 옆의 메모)를 따르세요. 이 저장소에는 설치 프로그램이나 자격 증명이 포함되지 않습니다.

```bash
cd freight-hub

## 기술 스택

- Python(핵심 서비스)
- 웹 프론트엔드 + 브라우저 확장

## 기여

이슈와 풀 리퀘스트를 환영합니다. 자세한 내용은 [CONTRIBUTING.md](CONTRIBUTING.md)를 참고하세요. [SECURITY.md](SECURITY.md)가 있으면 그 안내에 따라 보안 문제를 비공개로 보고하고, 참여 시 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)를 지켜 주세요.

## 라이선스

이 저장소에는 LICENSE 파일이 없어 라이선스가 지정되지 않았습니다.
