# 야쇼미뜨라 연구·번역 로컬 이관 꾸러미

이 꾸러미는 담진스님과 진행한 야쇼미뜨라 『명료한 뜻풀이』 제1–3품의 연구·번역을 다른 작업 환경에서 이어가기 위한 자료입니다. 기준일은 **2026년 11월 28일**입니다.

프로젝트의 [GitHub 저장소](https://github.com/biwoom/yasomitra_sphutartha)는 `main` 브랜치를 사용합니다. Git 원격 `origin` 주소는 `https://github.com/biwoom/yasomitra_sphutartha.git`입니다.

## 먼저 읽을 문서

1. [상세 이관 설명서](Yasomitra_연구번역_로컬이관_설명서.md): 연구의 목적, 대화에서 형성된 원칙, 성과와 한계, 이어갈 작업을 설명합니다.
2. [AGENTS.md](AGENTS.md): 새 작업자가 반드시 따를 프로젝트 지침입니다.
3. [작업 현황](STATUS.md)과 [다음 작업 지시문](NEXT_ACTION.md): 완료된 일과 다음에 할 일을 구별합니다.
4. [연구·번역 절차](docs/04_TRANSLATION_AND_RESEARCH_PROTOCOL.md), [결정·미해결 기록](docs/05_DECISION_AND_ISSUE_REGISTER.md), [용어표](references/TERMINOLOGY.tsv): 실제 번역과 감수에 사용합니다.
5. [로컬 도구](docs/07_LOCAL_TOOLS.md): 파일·대역 대응 검증 및 품 추출 방법입니다.

## 빠른 시작

압축을 푼 폴더에서 다음 명령을 실행합니다. Python 3.10 이상을 기준으로 하며, 포함된 실행 도구는 표준 라이브러리만 사용합니다.

```bash
python3 -B scripts/verify_package.py .
python3 -B -m unittest discover -s scripts/tests -v
```

이 검증은 전승된 원문과 번역 자료의 대응·누락·파일 손상을 확인합니다. 범어 문법과 교학적 해석의 타당성을 자동으로 보증하지는 않습니다. 새 에이전트에게는 [NEXT_ACTION.md](NEXT_ACTION.md)의 준비 점검 지시문을 그대로 전달할 수 있습니다.

## 폴더 안내

| 경로 | 내용 |
|---|---|
| `translations/chapter_01/` | A–D 대역 4문서와 별도 상세목차 |
| `translations/chapter_02/` | 주제별 대역 7문서와 별도 상세목차 |
| `translations/chapter_03/` | 제3품 전체 대역 6문서와 별도 상세목차 |
| `research/early_studies/` | A.2–A.5 범어 추출본, 초기 목차·원문, A.6 연구문서 |
| `research/prior_overviews/` | 사용자가 제공한 앞선 총론·개요. 참고자료이며 원전이 아닙니다. |
| `sources/` | 제공된 범어·한역·범한대조·티베트어 보조 자료 |
| `work/` | 원문 단위, 번역 JSON, 범위·검증 기록. 초고 생성용 일회성 스크립트는 제외했습니다. |
| `docs/` | 대화 이력, 작업물 현황, 서지, 연구 절차, 판단 기록, 운영 방식 |
| `agents/` | 총괄·범어·교학·용어·편집 감수 역할 지침 |
| `skills/` | 같은 작업 원칙을 재사용하는 스킬의 이관용 사본 |
| `templates/` | 대역 단위, 각주, 감수 기록, 작업 상태 템플릿 |
| `scripts/`, `scripts/tests/` | 이동 가능한 검증·추출·문서 생성 도구와 실제 오류 사례 테스트 |
| `references/` | 용어표, 원천자료 목록, 파일 해시 목록 |
| `reports/` | 이번 이관의 실제 검증 결과 |

제1–3품은 모두 범어 원문을 `original` 코드블록에 싣고 각 품의 00번 상세목차에서 본문으로 연결합니다. 현행판에는 본문 17개와 목차 3개가 있습니다.

## 스킬과 역할 지침 사용

재사용 스킬은 `skills/yasomitra-research-translation/`에 있습니다. 지원 환경에서는 이 폴더를 해당 환경의 스킬 설치 위치에 복사하여 사용하고, 자동 인식이 없는 환경에서는 `SKILL.md`와 그 참조 문서를 직접 읽게 합니다. 환경별 설치 위치는 사용하는 도구의 실제 지침을 확인합니다. 이 폴더를 프로젝트 안에 두었다는 사실만으로 자동 실행된다고 가정하지 않습니다.

현재 대화 환경에도 **야쇼미뜨라 범어 연구·번역** 스킬을 별도로 생성했습니다. 로컬 이관본은 특정 계정이나 온라인 서비스 없이도 지침을 읽을 수 있게 구성했습니다.

역할 분담은 `agents/`의 다섯 문서를 사용합니다. 여러 에이전트를 지원하지 않으면 동일한 검토 역할을 순서대로 수행하면 됩니다.

## 이번 이관의 확인 기록

- [이관 검증 설명](reports/HANDOFF_VALIDATION.md): 확인 범위, 실제 도구 실행 결과, 남은 한계.
- [새 작업자 감수 시험](reports/SKILL_FORWARD_CHECK.md): III-04-007 한 단위를 지침에 따라 검토한 실제 연구 노트. 기존 번역에는 변경을 적용하지 않았습니다.
- `reports/verification.json`, `reports/unit_tests.txt`: 파일·구조 검증 및 14개 테스트의 실행 기록.
