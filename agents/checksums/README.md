# 대조 기준과 판별용 SHA-256

| 기록 | 확인 대상 |
|---|---|
| [초고 기준 SHA-256](draft-reference.sha256) | 2026-11-29에 대조한 55개 초고. 이전 경로와 당시 해시를 보존했다. [1차 고정판](https://github.com/biwoom/yasomitra_sphutartha/tree/593dc1c148760db27cb7cabc8b33976bb3edcd08/translations-1st-draft) |
| [현행 초고 SHA-256](draft-current.sha256) | 현재 경로와 내부 링크가 반영된 55개 작업 파일 |
| [현행 학술 본문 SHA-256](academic-current.sha256) | 현재 경로와 내부 링크가 반영된 제1–9품 학술 본문 55개 |
| [이동 전 학술 본문 ZIP](academic-pre-reorganization.zip) | 제2품 학술본 현행 원고 7개와 제4품 학술본 v0.1 원고 9개. 기존 인용 해시에 해당하는 바이트와 `SHA256SUMS`를 보존했다. |
| [제1품 v0.3 보존판](../../translations/2nd-academic/chapter_01/판본/제1품-v0.3.zip) · [제3품 v0.1 고정판](https://github.com/biwoom/yasomitra_sphutartha/tree/dbc539668359155561b23498404cb7576efbe6c4/translations-2nd-academic/chapter_03) | 제1·3품에서 인용하는 고정판 |

현행 파일은 저장소 루트에서 다음과 같이 확인한다.

```sh
shasum -a 256 -c agents/checksums/draft-current.sha256
shasum -a 256 -c agents/checksums/academic-current.sha256
```

이번 경로 이동과 링크 갱신으로 일부 원고의 파일 해시가 달라졌다. 범어 원문과 한국어 번역의 대역 ID는 이어진다. 현행 파일을 후속 교정으로 갱신할 때는 품의 판 정보와 현행 해시를 함께 갱신하고, 인용에 쓰인 고정판의 식별값과 보존 위치를 기록한다.
