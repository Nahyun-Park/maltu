# logtail-cli

로그를 레벨별로 걸러 보는 CLI 도구입니다.

## 설치

```bash
npm install -g logtail-cli
```

## 사용법

`--level` 옵션으로 로그 레벨을 거를 수 있습니다. 기본값은 `info`입니다.

```bash
logtail ./logs/app.log --level error
```
