# 야쇼미뜨라 『명료한 뜻풀이』 제1–9품

## 서지·AI 작업 이력 및 번역문서 삽입용 머리말

> 현재 원고에는 [감수 지침의 간략 머리말](../agents/guides/academic.md#ai-공개와-문서별-기록)을 적용한다. 아래 표는 작성 당시 자료를 대조할 때 참고한다.

**정보 정리 기준일:** 2026-11-29, 한국 표준시  
**이 메타데이터 문서의 판:** v1.0  
**용도:** 기존 제1–9품 번역문서의 첫머리에 서지와 AI 작업 정보를 추가하기 위한 통합 기준 문서  
**적용 대상:** 현재 확인한 본문 번역문서 52개, 논리적 대역 단위 1,153개

이 문서는 아홉 품의 실제 번역본·별도 목차·편집 안내·완료 기록을 대조하여 작성했다. 품별 개요와 **52개 파일 각각에 바로 옮겨 넣을 수 있는 Markdown 머리말**을 수록한다. 기존 번역문서의 본문·각주·파일명은 이 작업에서 변경하지 않았다. 별도 목차·안내문·초기 연구 추출본은 52개 본문 문서 수에 포함하지 않는다.

이번 메타데이터 정리에는 ChatGPT의 현재 대화 안내명 **GPT-6 Astra Pro**를 사용했다. 이것은 이 정보 정리 작업의 모델 표기이며, 이전 모든 품의 번역·검토 모델을 동일하게 확정하는 정보가 아니다.

**빠른 이동:** [사용 방법](#usage) · [공통 서지](#common-bibliography) · [품별 현황·52개 머리말](#overview) · [적용·갱신 규칙](#update-rules) · [후속 이력 표](#history-template) · [확인 범위](#verification)

<a id="usage"></a>

## 1. 사용 방법과 기록 기준

1. 아래 품별 문서 목록에서 대상 파일명을 찾는다.
2. 그 파일의 ‘삽입용 머리말’ 코드블록 안의 내용을 복사하여, 기존 품명·문서 제목 뒤와 첫 번역 대목 앞에 넣는다. 바깥 코드블록 표지는 복사하지 않는다.
3. 해당 파일의 쪽수·대역 ID·제목이 현재 원고와 같은지 확인한다. 원고가 이후 개정되었다면 이 문서의 값을 그대로 덮어쓰지 않고 최신 근거에 따라 조정한다.
4. 같은 항목이 기존 머리말에 있으면 통합하여 중복을 줄인다. 원문·번역·각주·대역 ID·상세목차의 배치는 유지한다.
5. 후속 모델이나 사람이 검토한 경우에는 실제 담당·범위·날짜를 새 이력으로 추가한다. 초고 작성 이력을 지우고 마지막 검토 모델만 남기지 않는다.

**품 전체 완료일과 개별 파일의 최초 작성·완료·수정일은 다른 정보이다.** 제4–9품의 명시 완료일은 각 품 묶음의 완료 기록으로 제시했다. 각 분할 파일에 별도의 날짜 기록이 없는 경우 해당 필드는 미확인으로 남겼다. 파일 생성·수정 시각, 저장 서비스의 내부 버전 번호, 메타데이터 정리 날짜로 원번역 날짜를 대신하지 않았다.

**모델 확인의 수준도 구별한다.** 제1–8품은 확인한 작업·결과물 문서에 특정 모델명이 없으므로 ‘세부 모델명·버전 미확인’이라고 적는다. 제9품에는 작업 직후의 대화에서 GPT-6 Astra Pro라는 총괄 모델 안내가 있으므로 ‘대화 내 안내 기준’으로만 기록한다. 어느 품에서도 세부 API ID·고정 스냅숏·추론 설정이나 모든 하위 에이전트의 실행 모델을 확인했다고 표시하지 않는다. ‘미확인’은 조사한 기록 범위의 한계이며, 다른 곳에도 정보가 전혀 없다는 단정이 아니다.

**AI 검토와 사람 감수는 별도 항목이다.** 원문 대조·역할별 교차 검토·구조 검증의 기록을 사람의 전편 학술 감수로 바꾸어 쓰지 않는다. 사용자의 번역 기획·용어 기준 설정·개별 문제 제기는 ‘번역 기획·기준 설정’으로 표시하고, 사람의 전수 감수는 담당자·범위·일자를 확인한 뒤 갱신한다.

### 기록할 때 구별할 네 가지 날짜

| 항목 | 이 프로젝트에서의 값·처리 |
|---|---|
| 범어 인쇄판 간행 연도 | Wogihara 편, Tokyo, 1932–1936 |
| 전자본 날짜 | GRETIL TEI 헤더 2020-07-31 |
| 번역 초고 완료일 | 제1–3품 정확한 날짜 미확인; 제4품 2026-11-28; 제5–9품 2026-11-29 |
| 이번 서지·AI 정보 정리일 | 2026-11-29; 원번역이나 본문 개정 날짜로 소급하지 않음 |

제1–3품은 2026-11-28 이관 기록에서 이미 완역 초고 상태로 확인된다. 해당 이관 문서는 이 날짜가 개별 작업의 착수·완료일이 아니라고 명시하므로, ‘2026-11-28 번역 완료’로 바꾸지 않았다.

<a id="common-bibliography"></a>

## 2. 공통 서지와 출처

### 2.1 원전과 직접 사용 대본

**Yaśomitra. Sphuṭārthā Abhidharmakośavyākhyā. Edited by Unrai Wogihara. Tokyo, 1932–1936. 이에 근거한 사용자 제공 GRETIL TEI XML 전자본.**

직접 사용한 파일의 원래 이름은 Yasomitra-Sphutartha-Wogihara-GRETIL.xml이다. 같은 계열 HTML은 열람·검색 보조 자료로 구별한다. 인쇄판의 서지를 기재했다는 사실과 해당 인쇄판 전면을 직접 교감했다는 주장은 별개이다.

| 전자본 서지 항목 | 확인 내용 |
|---|---|
| 원저자 | Yaśomitra — 야쇼미뜨라 |
| 원전 서명 | Sphuṭārthā Abhidharmakośavyākhyā — 이 프로젝트의 한국어 서명 『명료한 뜻풀이』 |
| 기반 판본 | Unrai Wogihara 편, Tokyo, 1932–1936 |
| 전자본 제공기관 | Göttingen Register of Electronic Texts in Indian Languages(GRETIL), SUB Göttingen |
| 데이터 입력 | Seishi Karashima |
| 전자본 교정 | Siglinde Dietz, pp.1–440; Klaus Wille, pp.441–723 |
| 각 품이 속한 전자본 교정 범위 | 제1–4품은 Dietz의 쪽수 범위, 제5–9품은 Wille의 쪽수 범위 |
| 전자본 헤더 날짜 | 2020-07-31 |
| 헤더에 표시된 이용 조건 | Creative Commons Attribution–NonCommercial–ShareAlike 4.0 International(CC BY-NC-SA 4.0) |

위 입력·교정자는 **범어 전자본의 작성 이력**에 속한다. 한국어 번역의 AI 담당자 또는 사람 감수자 항목에 옮겨 적지 않는다.


- [GRETIL 원문 및 서지 헤더](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm)
- [표시된 CC BY-NC-SA 4.0 안내](https://creativecommons.org/licenses/by-nc-sa/4.0/)

이번 정리에 사용한 제공 XML의 SHA-256: `b26fb944dc9c9897927726cf6743472d1c7295e7e7b72f9f6d27dbee8f5632bb`.

### 2.2 용어와 대조 자료의 표기

이 대역은 야쇼미뜨라 주석을 한국어로 새로 옮긴 초고이다. 현장역 및 권오민역 계열의 주요 용어 관용을 기존 품의 실제 용례와 함께 계승했다. 이 용어 계승을 야쇼미뜨라 주석 전체에 대한 현장역·권오민역의 존재나 전편 직접 대조 완료로 표시하지 않는다.

각 문서에서 실제 확인한 세친 범어 본론·한역 본론·다른 주석·문법서·사전의 범위는 해당 각주를 따른다. 아래 자료는 대조 대상과 원전 저작을 구별하기 위한 공통 참조이다.

- [현장역 『아비달마구사론』 T1558, T29](https://cbetaonline.dila.edu.tw/zh/T1558): 세친 본론의 한역 병행.
- [진제역 『아비달마구사석론』 T1559, T29](https://cbetaonline.dila.edu.tw/zh/T1559): 별도 한역 계열의 병행.
- [보광 『구사론기』 T1821, T41](https://cbetaonline.dila.edu.tw/zh/T1821): 중국 주석의 설명과 화자 배당 비교.

### 2.3 AI 정보 표기의 참고 근거

도구명·구체적인 모델명 또는 버전·제공기관·생성일을 기록하고 AI의 역할을 별도로 밝히는 원칙은 [MLA의 2025년 개정 AI 인용 안내](https://style.mla.org/citing-generative-ai-updated-revised/)를 참고하였다. 모델명과 고정 실행 버전의 구별은 [OpenAI API의 호환성 안내](https://developers.openai.com/api/reference/overview#backwards-compatibility)를 참고하였다. 두 문서는 표기 방법의 근거이며 과거 번역의 실제 모델을 입증하는 실행 기록은 아니다.

<a id="overview"></a>

## 3. 제1–9품 전체 현황

쪽수는 제공 Wogihara 계열 전자본의 인쇄면 표지를 따른다. 단위 수는 편집한 논리적 대역 단위 수이며 게송 수와 같지 않다.

| 품 | 범어 통일 표제 | 쪽수 | 본문 파일 | 대역 단위 | 품 전체 초고 완료 정보 | 모델 정보 |
|---|---|---|---|---|---|---|
| [제1 분별계품](#chapter-01) | Dhātunirdeśa | 1–91 | 1 | 177 | 정확한 일자 미확인; 11-28 이관 당시 완료 확인 | 세부 모델 미확인 |
| [제2 분별근품](#chapter-02) | Indriyanirdeśa | 93–252 | 7 | 247 | 정확한 일자 미확인; 11-28 이관 당시 완료 확인 | 세부 모델 미확인 |
| [제3 분별세품](#chapter-03) | Lokanirdeśa | 253–344 | 6 | 150 | 정확한 일자 미확인; 11-28 이관 당시 완료 확인 | 세부 모델 미확인 |
| [제4 분별업품](#chapter-04) | Karmanirdeśa | 345–440 | 9 | 192 | 2026-11-28 | 세부 모델 미확인 |
| [제5 분별수면품](#chapter-05) | Anuśayanirdeśa | 441–511 | 7 | 93 | 2026-11-29 | 세부 모델 미확인 |
| [제6 분별현성품](#chapter-06) | Pudgalamārganirdeśa | 513–609 | 9 | 123 | 2026-11-29 | 세부 모델 미확인 |
| [제7 분별지품](#chapter-07) | Jñānanirdeśa | 611–661 | 5 | 68 | 2026-11-29 | 세부 모델 미확인 |
| [제8 분별정품](#chapter-08) | Samāpattinirdeśa | 663–695 | 4 | 56 | 2026-11-29 | 세부 모델 미확인 |
| [제9 파집아품](#chapter-09) | Pudgalaviniścaya | 697–723 | 4 | 47 | 2026-11-29 | GPT-6 Astra Pro〔대화 안내명〕 |

**합계: 본문 번역문서 52개, 대역 단위 1,153개.** 모든 품의 현재 원고 상태는 전체 대역 초고이다.

아래의 삽입용 머리말에는 기존 문서의 실제 파일명·제목·범위·기록 상태를 반영했다. 각 코드블록은 독립적으로 복사할 수 있으며, 대본 링크도 포함한다. 기록된 완료일은 반드시 ‘품 전체 초고 완료 정보’라는 항목명과 함께 사용한다.

---

<a id="chapter-01"></a>

## 4. 제1 분별계품(分別界品)

**범어 통일 표제:** Dhātunirdeśa  
**실제 대본 표제:** `I (dhātunirdeśo nāma prathamaṃ kośasthānam)`  
**품 전체 범위:** pp.1–91 · 본문 1문서 · 177대역 단위  
**품 전체 완료 정보:** 정확한 완료일 미확인; 2026-11-28 이관 점검 당시 완역 초고 상태 확인

**범위·편집상 주의:**

- 첫 서명과 야쇼미뜨라의 서문·귀경게를 포함한다. 현재 전체 대역은 pp.1–91이며 뒤의 p.92 공백면은 범위에 넣지 않는다.
- A001–D038은 단순 연속번호가 아니다. A020-01–A020-20 등의 세부 단위를 포함한 실제 합계가 177개이다.
- 초기 A.2–A.6 연구문서 및 초기 원문 추출본과 현재 전체 대역을 구별한다. 이 머리말의 적용 대상은 아래 전체 대역 1문서이다.
- 사용자의 율비바사·무표색 관련 개별 피드백은 연구 이력에 남아 있다. 이를 사람의 전편 감수 완료로 바꾸어 적지 않는다.

**실제 마지막 원문:** `ācāryayaśomitrakṛtau sphuṭārthāyām abhidharmakośavyākhyāyāṃ dhātunirdeśo nāma prathamaṃ kośasthānam.`

### 문서별 적용값

| 대상 파일·삽입용 머리말 | 쪽수 | 대역 ID 첫–끝 | 단위 수 |
|---|---|---|---|
| [Yasomitra_Dhatunirdesa_I_범어한국어대역_전체.md](#header-01-all) | 1–91 | A001–D038 | 177 |

<a id="header-01-all"></a>

### 삽입용 머리말 — Yasomitra_Dhatunirdesa_I_범어한국어대역_전체.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제1 분별계품(分別界品) · Dhātunirdeśa |
| 대본의 실제 품명 | `I (dhātunirdeśo nāma prathamaṃ kośasthānam)` |
| 이 문서 | 범어·한국어 대역 — 전체 번역 및 각주 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.1–91; 서명·서문부터 제1품 품말까지; 마지막 현재 주석 표지 I.47 |
| 이 문서의 대역 범위 | A001–D038 (177개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 원문 대응·구조 확인 및 일부 쟁점의 병행문·독법 검토 기록. 모든 문장의 독립 최종 감수 완료를 뜻하지 않음. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 정확한 완료일 미확인; 2026-11-28 이관 점검 당시 완역 초고 상태 확인 |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

### 이 품의 정보 근거

- `Yasomitra_Dhatunirdesa_I_범어한국어대역_전체.md`: 머리말, 첫·끝 대역 ID, 대본·방법 각주.
- `chapter1_work/all_source_units.json`: 실제 원문 순서·대역 ID·범위.
- `chapter1_work/final_validation.json`: 산출물 경로·해시·단위 수·원문 커버리지.
- `yasomitra_handoff_2026-11-28/STATUS.md` 및 `docs/01_RESEARCH_HISTORY.md`·`docs/02_ARTIFACT_STATUS.md`: 이관 당시 초고 완료 상태, 날짜와 감수 수준의 한계.
- 위 docs 경로는 이관 꾸러미 `yasomitra_handoff_2026-11-28/` 아래의 경로이다.

---

<a id="chapter-02"></a>

## 5. 제2 분별근품(分別根品)

**범어 통일 표제:** Indriyanirdeśa  
**실제 대본 표제:** `II (indriyanirdeśo nāma dvitīyaṃ kośasthānam)`  
**품 전체 범위:** pp.93–252 · 본문 7문서 · 247대역 단위  
**품 전체 완료 정보:** 정확한 완료일 미확인; 2026-11-28 이관 점검 당시 완역 초고 상태 확인

**범위·편집상 주의:**

- 품명부터 품말까지 pp.93–252를 포함한다. 이 품의 7개 본문 파일을 적용 대상으로 삼는다.
- 기존 제1·2품의 내부 목차와 원문 배치 형식은 당시 편집 방식이다. 서지 머리말 추가와 본문 형식 개편은 별개 작업이다.

**실제 마지막 원문:** `ācāryayaśomitrakṛtāyām abhidharmakośavyākhyāyām indriyanirdeśo nāma dvitīyaṃ kośasthānaṃ samāptaṃ.`

### 문서별 적용값

| 대상 파일·삽입용 머리말 | 쪽수 | 대역 ID 첫–끝 | 단위 수 |
|---|---|---|---|
| [Yasomitra_Indriyanirdesa_II_01_이십이근.md](#header-02-01) | 93–123 | II-01-001–II-01-044 | 44 |
| [Yasomitra_Indriyanirdesa_II_02_공생과심심소.md](#header-02-02) | 123–142 | II-02-001–II-02-032 | 32 |
| [Yasomitra_Indriyanirdesa_II_03_득과비득.md](#header-02-03) | 142–157 | II-03-001–II-03-022 | 22 |
| [Yasomitra_Indriyanirdesa_II_04_심불상응행.md](#header-02-04) | 157–188 | II-04-001–II-04-049 | 49 |
| [Yasomitra_Indriyanirdesa_II_05_육인.md](#header-02-05) | 188–216 | II-05-001–II-05-044 | 44 |
| [Yasomitra_Indriyanirdesa_II_06_오과와인과.md](#header-02-06) | 216–232 | II-06-001–II-06-024 | 24 |
| [Yasomitra_Indriyanirdesa_II_07_사연과심상속.md](#header-02-07) | 232–252 | II-07-001–II-07-032 | 32 |

<a id="header-02-01"></a>

### 삽입용 머리말 — Yasomitra_Indriyanirdesa_II_01_이십이근.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제2 분별근품(分別根品) · Indriyanirdeśa |
| 대본의 실제 품명 | `II (indriyanirdeśo nāma dvitīyaṃ kośasthānam)` |
| 이 문서 | 이십이근의 뜻과 분류 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.93–123; II.1–22 |
| 이 문서의 대역 범위 | II-01-001–II-01-044 (44개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 원문 대응·구조 확인 및 일부 단위별 대조·검토 기록. 모든 문장의 독립 최종 감수 완료를 뜻하지 않음. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 정확한 완료일 미확인; 2026-11-28 이관 점검 당시 완역 초고 상태 확인 |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-02-02"></a>

### 삽입용 머리말 — Yasomitra_Indriyanirdesa_II_02_공생과심심소.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제2 분별근품(分別根品) · Indriyanirdeśa |
| 대본의 실제 품명 | `II (indriyanirdeśo nāma dvitīyaṃ kośasthānam)` |
| 이 문서 | 함께 생기는 법과 심·심소 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.123–142; II.23–35 |
| 이 문서의 대역 범위 | II-02-001–II-02-032 (32개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 원문 대응·구조 확인 및 일부 단위별 대조·검토 기록. 모든 문장의 독립 최종 감수 완료를 뜻하지 않음. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 정확한 완료일 미확인; 2026-11-28 이관 점검 당시 완역 초고 상태 확인 |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-02-03"></a>

### 삽입용 머리말 — Yasomitra_Indriyanirdesa_II_03_득과비득.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제2 분별근품(分別根品) · Indriyanirdeśa |
| 대본의 실제 품명 | `II (indriyanirdeśo nāma dvitīyaṃ kośasthānam)` |
| 이 문서 | 심불상응행의 정립과 득·비득 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.142–157; II.36–41 |
| 이 문서의 대역 범위 | II-03-001–II-03-022 (22개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 원문 대응·구조 확인 및 일부 단위별 대조·검토 기록. 모든 문장의 독립 최종 감수 완료를 뜻하지 않음. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 정확한 완료일 미확인; 2026-11-28 이관 점검 당시 완역 초고 상태 확인 |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-02-04"></a>

### 삽입용 머리말 — Yasomitra_Indriyanirdesa_II_04_심불상응행.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제2 분별근품(分別根品) · Indriyanirdeśa |
| 대본의 실제 품명 | `II (indriyanirdeśo nāma dvitīyaṃ kośasthānam)` |
| 이 문서 | 동분·두 선정·명근·유위상·명구문 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.157–188; II.42–49 |
| 이 문서의 대역 범위 | II-04-001–II-04-049 (49개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 원문 대응·구조 확인 및 일부 단위별 대조·검토 기록. 모든 문장의 독립 최종 감수 완료를 뜻하지 않음. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 정확한 완료일 미확인; 2026-11-28 이관 점검 당시 완역 초고 상태 확인 |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-02-05"></a>

### 삽입용 머리말 — Yasomitra_Indriyanirdesa_II_05_육인.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제2 분별근품(分別根品) · Indriyanirdeśa |
| 대본의 실제 품명 | `II (indriyanirdeśo nāma dvitīyaṃ kośasthānam)` |
| 이 문서 | 여섯 원인의 정의와 관계 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.188–216; II.50–56ab |
| 이 문서의 대역 범위 | II-05-001–II-05-044 (44개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 원문 대응·구조 확인 및 일부 단위별 대조·검토 기록. 모든 문장의 독립 최종 감수 완료를 뜻하지 않음. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 정확한 완료일 미확인; 2026-11-28 이관 점검 당시 완역 초고 상태 확인 |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-02-06"></a>

### 삽입용 머리말 — Yasomitra_Indriyanirdesa_II_06_오과와인과.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제2 분별근품(分別根品) · Indriyanirdeśa |
| 대본의 실제 품명 | `II (indriyanirdeśo nāma dvitīyaṃ kośasthānam)` |
| 이 문서 | 다섯 결과와 원인의 작용 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.216–232; II.56cd–62ab |
| 이 문서의 대역 범위 | II-06-001–II-06-024 (24개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 원문 대응·구조 확인 및 일부 단위별 대조·검토 기록. 모든 문장의 독립 최종 감수 완료를 뜻하지 않음. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 정확한 완료일 미확인; 2026-11-28 이관 점검 당시 완역 초고 상태 확인 |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-02-07"></a>

### 삽입용 머리말 — Yasomitra_Indriyanirdesa_II_07_사연과심상속.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제2 분별근품(分別根品) · Indriyanirdeśa |
| 대본의 실제 품명 | `II (indriyanirdeśo nāma dvitīyaṃ kośasthānam)` |
| 이 문서 | 네 연과 마음의 연속 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.232–252; II.62cd–74·품말 |
| 이 문서의 대역 범위 | II-07-001–II-07-032 (32개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 원문 대응·구조 확인 및 일부 단위별 대조·검토 기록. 모든 문장의 독립 최종 감수 완료를 뜻하지 않음. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 정확한 완료일 미확인; 2026-11-28 이관 점검 당시 완역 초고 상태 확인 |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

### 이 품의 정보 근거

- `Yasomitra_Indriyanirdesa_II_01_이십이근.md`: 머리말, 첫·끝 대역 ID, 대본·방법 각주.
- `Yasomitra_Indriyanirdesa_II_02_공생과심심소.md`: 머리말, 첫·끝 대역 ID, 대본·방법 각주.
- `Yasomitra_Indriyanirdesa_II_03_득과비득.md`: 머리말, 첫·끝 대역 ID, 대본·방법 각주.
- `Yasomitra_Indriyanirdesa_II_04_심불상응행.md`: 머리말, 첫·끝 대역 ID, 대본·방법 각주.
- `Yasomitra_Indriyanirdesa_II_05_육인.md`: 머리말, 첫·끝 대역 ID, 대본·방법 각주.
- `Yasomitra_Indriyanirdesa_II_06_오과와인과.md`: 머리말, 첫·끝 대역 ID, 대본·방법 각주.
- `Yasomitra_Indriyanirdesa_II_07_사연과심상속.md`: 머리말, 첫·끝 대역 ID, 대본·방법 각주.
- `chapter2_work/all_source_units.json`: 실제 원문 순서·대역 ID·범위.
- `chapter2_work/manifest.json`: 산출물·단위 수와 완료/저장 상태.
- `yasomitra_handoff_2026-11-28/STATUS.md` 및 `docs/01_RESEARCH_HISTORY.md`·`docs/02_ARTIFACT_STATUS.md`: 이관 당시 초고 완료 상태, 날짜와 감수 수준의 한계.
- 위 docs 경로는 이관 꾸러미 `yasomitra_handoff_2026-11-28/` 아래의 경로이다.

---

<a id="chapter-03"></a>

## 6. 제3 분별세품(分別世品)

**범어 통일 표제:** Lokanirdeśa  
**실제 대본 표제:** `III (lokanirdeśo nāma tṛtīyaṃ kośasthānam)`  
**품 전체 범위:** pp.253–344 · 본문 6문서 · 150대역 단위  
**품 전체 완료 정보:** 정확한 완료일 미확인; 2026-11-28 이관 점검 당시 완역 초고 상태 확인

**범위·편집상 주의:**

- 품명부터 품말까지 pp.253–344를 포함한다. 별도 상세목차는 6개 본문 번역문서 수에 포함하지 않는다.
- 마지막 명시적 전자본 게송 표제는 III.98,99이며 그 뒤의 긴 주석과 품말도 포함한다. 외부 게송번호를 추정하여 새 번호로 대체하지 않는다.
- 이관 때 기록한 III-04-007의 후속 감수 제안은 그 기록상 미적용이다. 머리말 추가만으로 해당 제안이 본문에 반영되었다고 표시하지 않는다.

**실제 마지막 원문:** `ācāryayaśomitrakṛtāyāṃ sphuṭarthāyām abhidharmakośe vyākhyāyāṃ tṛtīyaṃ kośasthānaṃ. 3.`

### 문서별 적용값

| 대상 파일·삽입용 머리말 | 쪽수 | 대역 ID 첫–끝 | 단위 수 |
|---|---|---|---|
| [Yasomitra_Lokanirdesa_III_01_삼계와유정분류.md](#header-03-01) | 253–265 | III-01-001–III-01-019 | 19 |
| [Yasomitra_Lokanirdesa_III_02_사생중유입태.md](#header-03-02) | 265–284 | III-02-001–III-02-029 | 29 |
| [Yasomitra_Lokanirdesa_III_03_십이연기와무명.md](#header-03-03) | 284–303 | III-03-001–III-03-029 | 29 |
| [Yasomitra_Lokanirdesa_III_04_명색촉수와생사.md](#header-03-04) | 303–323 | III-04-001–III-04-033 | 33 |
| [Yasomitra_Lokanirdesa_III_05_기세간과척도.md](#header-03-05) | 324–333 | III-05-001–III-05-022 | 22 |
| [Yasomitra_Lokanirdesa_III_06_겁성괴물질론.md](#header-03-06) | 333–344 | III-06-001–III-06-018 | 18 |

<a id="header-03-01"></a>

### 삽입용 머리말 — Yasomitra_Lokanirdesa_III_01_삼계와유정분류.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제3 분별세품(分別世品) · Lokanirdeśa |
| 대본의 실제 품명 | `III (lokanirdeśo nāma tṛtīyaṃ kośasthānam)` |
| 이 문서 | 삼계·오취·식주와 유정의 분류 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.253–265; III.1–8ab |
| 이 문서의 대역 범위 | III-01-001–III-01-019 (19개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 전 범위 원문·번역 대조와 지정 쟁점의 AI 교차 검토 기록. 후속 감수 제안은 적용 여부를 따로 확인함. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 정확한 완료일 미확인; 2026-11-28 이관 점검 당시 완역 초고 상태 확인 |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-03-02"></a>

### 삽입용 머리말 — Yasomitra_Lokanirdesa_III_02_사생중유입태.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제3 분별세품(分別世品) · Lokanirdeśa |
| 대본의 실제 품명 | `III (lokanirdeśo nāma tṛtīyaṃ kośasthānam)` |
| 이 문서 | 사생·중유·입태와 생사의 상속 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.265–284; III.8cd–19 |
| 이 문서의 대역 범위 | III-02-001–III-02-029 (29개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 전 범위 원문·번역 대조와 지정 쟁점의 AI 교차 검토 기록. 후속 감수 제안은 적용 여부를 따로 확인함. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 정확한 완료일 미확인; 2026-11-28 이관 점검 당시 완역 초고 상태 확인 |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-03-03"></a>

### 삽입용 머리말 — Yasomitra_Lokanirdesa_III_03_십이연기와무명.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제3 분별세품(分別世品) · Lokanirdeśa |
| 대본의 실제 품명 | `III (lokanirdeśo nāma tṛtīyaṃ kośasthānam)` |
| 이 문서 | 십이연기의 해석과 무명 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.284–303; III.20–29 |
| 이 문서의 대역 범위 | III-03-001–III-03-029 (29개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 전 범위 원문·번역 대조와 지정 쟁점의 AI 교차 검토 기록. 후속 감수 제안은 적용 여부를 따로 확인함. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 정확한 완료일 미확인; 2026-11-28 이관 점검 당시 완역 초고 상태 확인 |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-03-04"></a>

### 삽입용 머리말 — Yasomitra_Lokanirdesa_III_04_명색촉수와생사.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제3 분별세품(分別世品) · Lokanirdeśa |
| 대본의 실제 품명 | `III (lokanirdeśo nāma tṛtīyaṃ kośasthānam)` |
| 이 문서 | 명색·촉·수·사식과 생사의 과정 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.303–323; III.30–44 |
| 이 문서의 대역 범위 | III-04-001–III-04-033 (33개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 전 범위 원문·번역 대조와 지정 쟁점의 AI 교차 검토 기록. 후속 감수 제안은 적용 여부를 따로 확인함. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 정확한 완료일 미확인; 2026-11-28 이관 점검 당시 완역 초고 상태 확인 |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-03-05"></a>

### 삽입용 머리말 — Yasomitra_Lokanirdesa_III_05_기세간과척도.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제3 분별세품(分別世品) · Lokanirdeśa |
| 대본의 실제 품명 | `III (lokanirdeśo nāma tṛtīyaṃ kośasthānam)` |
| 이 문서 | 기세간의 구조와 크기·수명·시간의 척도 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.324–333; III.45–88 |
| 이 문서의 대역 범위 | III-05-001–III-05-022 (22개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 전 범위 원문·번역 대조와 지정 쟁점의 AI 교차 검토 기록. 후속 감수 제안은 적용 여부를 따로 확인함. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 정확한 완료일 미확인; 2026-11-28 이관 점검 당시 완역 초고 상태 확인 |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-03-06"></a>

### 삽입용 머리말 — Yasomitra_Lokanirdesa_III_06_겁성괴물질론.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제3 분별세품(分別世品) · Lokanirdeśa |
| 대본의 실제 품명 | `III (lokanirdeśo nāma tṛtīyaṃ kośasthānam)` |
| 이 문서 | 겁과 세계의 성괴 및 물질론 논쟁 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.333–344; III.89–99 표제 이하 품말 |
| 이 문서의 대역 범위 | III-06-001–III-06-018 (18개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 전 범위 원문·번역 대조와 지정 쟁점의 AI 교차 검토 기록. 후속 감수 제안은 적용 여부를 따로 확인함. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 정확한 완료일 미확인; 2026-11-28 이관 점검 당시 완역 초고 상태 확인 |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

### 이 품의 정보 근거

- `Yasomitra_Lokanirdesa_III_01_삼계와유정분류.md`: 머리말, 첫·끝 대역 ID, 대본·방법 각주.
- `Yasomitra_Lokanirdesa_III_02_사생중유입태.md`: 머리말, 첫·끝 대역 ID, 대본·방법 각주.
- `Yasomitra_Lokanirdesa_III_03_십이연기와무명.md`: 머리말, 첫·끝 대역 ID, 대본·방법 각주.
- `Yasomitra_Lokanirdesa_III_04_명색촉수와생사.md`: 머리말, 첫·끝 대역 ID, 대본·방법 각주.
- `Yasomitra_Lokanirdesa_III_05_기세간과척도.md`: 머리말, 첫·끝 대역 ID, 대본·방법 각주.
- `Yasomitra_Lokanirdesa_III_06_겁성괴물질론.md`: 머리말, 첫·끝 대역 ID, 대본·방법 각주.
- `chapter3_work/all_source_units.json`: 실제 원문 순서·대역 ID·범위.
- `chapter3_work/manifest.json`: 산출물·단위 수와 완료/저장 상태.
- `yasomitra_handoff_2026-11-28/STATUS.md` 및 `docs/01_RESEARCH_HISTORY.md`·`docs/02_ARTIFACT_STATUS.md`: 이관 당시 초고 완료 상태, 날짜와 감수 수준의 한계.
- 위 docs 경로는 이관 꾸러미 `yasomitra_handoff_2026-11-28/` 아래의 경로이다.

---

<a id="chapter-04"></a>

## 7. 제4 분별업품(分別業品)

**범어 통일 표제:** Karmanirdeśa  
**실제 대본 표제:** `IV karmanirdeśa`  
**품 전체 범위:** pp.345–440 · 본문 9문서 · 192대역 단위  
**품 전체 완료 정보:** 2026-11-28 (한국 표준시; 품 전체 초고 완료 기록)

**범위·편집상 주의:**

- 품명부터 IV.131 주석과 저자 결구까지 pp.345–440을 포함한다.
- 2026-11-28은 README와 작업 상태에 명시된 품 전체 초고 완료일이다. 각 파일의 별도 최초 작성일·완료일·최종 수정일은 확인되지 않는다.

**실제 마지막 원문:** `ācāryayaśomitrakṛtāyāṃ sphuṭārthāyām abhidharmakośavyākhyāyāṃ caturthakośasthānaṃ samāptaṃ. 4.`

### 문서별 적용값

| 대상 파일·삽입용 머리말 | 쪽수 | 대역 ID 첫–끝 | 단위 수 |
|---|---|---|---|
| [Yasomitra_Karmanirdesa_IV_01_업의성격과표업.md](#header-04-01) | 345–352 | IV-01-001–IV-01-016 | 16 |
| [Yasomitra_Karmanirdesa_IV_02_무표업논쟁과업의분류.md](#header-04-02) | 352–367 | IV-02-001–IV-02-024 | 24 |
| [Yasomitra_Karmanirdesa_IV_03_율의와표무표의성취.md](#header-04-03) | 367–375 | IV-03-001–IV-03-016 | 16 |
| [Yasomitra_Karmanirdesa_IV_04_율의의수득과상실.md](#header-04-04) | 375–389 | IV-04-001–IV-04-030 | 30 |
| [Yasomitra_Karmanirdesa_IV_05_업의이숙과수보.md](#header-04-05) | 389–400 | IV-05-001–IV-05-021 | 21 |
| [Yasomitra_Karmanirdesa_IV_06_십업도의체성과성립.md](#header-04-06) | 400–411 | IV-06-001–IV-06-020 | 20 |
| [Yasomitra_Karmanirdesa_IV_07_단선근과업과과의관계.md](#header-04-07) | 411–425 | IV-07-001–IV-07-027 | 27 |
| [Yasomitra_Karmanirdesa_IV_08_업장무간업과보살행.md](#header-04-08) | 425–433 | IV-08-001–IV-08-017 | 17 |
| [Yasomitra_Karmanirdesa_IV_09_복업사와보시계수.md](#header-04-09) | 433–440 | IV-09-001–IV-09-021 | 21 |

<a id="header-04-01"></a>

### 삽입용 머리말 — Yasomitra_Karmanirdesa_IV_01_업의성격과표업.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제4 분별업품(分別業品) · Karmanirdeśa |
| 대본의 실제 품명 | `IV karmanirdeśa` |
| 이 문서 | 업의 성격과 신·어표업 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.345–352; IV.1–4 |
| 이 문서의 대역 범위 | IV-01-001–IV-01-016 (16개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역 대조, 화자·부정·조건·열거·용어 검토 및 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-28 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-04-02"></a>

### 삽입용 머리말 — Yasomitra_Karmanirdesa_IV_02_무표업논쟁과업의분류.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제4 분별업품(分別業品) · Karmanirdeśa |
| 대본의 실제 품명 | `IV karmanirdeśa` |
| 이 문서 | 무표업의 실재 논쟁과 업의 분류 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.352–367; IV.5–14 |
| 이 문서의 대역 범위 | IV-02-001–IV-02-024 (24개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역 대조, 화자·부정·조건·열거·용어 검토 및 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-28 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-04-03"></a>

### 삽입용 머리말 — Yasomitra_Karmanirdesa_IV_03_율의와표무표의성취.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제4 분별업품(分別業品) · Karmanirdeśa |
| 대본의 실제 품명 | `IV karmanirdeśa` |
| 이 문서 | 율의의 종류와 표·무표의 성취 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.367–375; IV.15–28 |
| 이 문서의 대역 범위 | IV-03-001–IV-03-016 (16개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역 대조, 화자·부정·조건·열거·용어 검토 및 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-28 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-04-04"></a>

### 삽입용 머리말 — Yasomitra_Karmanirdesa_IV_04_율의의수득과상실.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제4 분별업품(分別業品) · Karmanirdeśa |
| 대본의 실제 품명 | `IV karmanirdeśa` |
| 이 문서 | 율의의 수득·상실과 성취 범위 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.375–389; IV.29–45 |
| 이 문서의 대역 범위 | IV-04-001–IV-04-030 (30개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역 대조, 화자·부정·조건·열거·용어 검토 및 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-28 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-04-05"></a>

### 삽입용 머리말 — Yasomitra_Karmanirdesa_IV_05_업의이숙과수보.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제4 분별업품(分別業品) · Karmanirdeśa |
| 대본의 실제 품명 | `IV karmanirdeśa` |
| 이 문서 | 업의 이숙·수보와 여러 업의 분류 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.389–400; IV.46–66 |
| 이 문서의 대역 범위 | IV-05-001–IV-05-021 (21개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역 대조, 화자·부정·조건·열거·용어 검토 및 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-28 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-04-06"></a>

### 삽입용 머리말 — Yasomitra_Karmanirdesa_IV_06_십업도의체성과성립.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제4 분별업품(分別業品) · Karmanirdeśa |
| 대본의 실제 품명 | `IV karmanirdeśa` |
| 이 문서 | 십업도의 체성과 성립 조건 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.400–411; IV.67–79 |
| 이 문서의 대역 범위 | IV-06-001–IV-06-020 (20개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역 대조, 화자·부정·조건·열거·용어 검토 및 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-28 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-04-07"></a>

### 삽입용 머리말 — Yasomitra_Karmanirdesa_IV_07_단선근과업과과의관계.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제4 분별업품(分別業品) · Karmanirdeśa |
| 대본의 실제 품명 | `IV karmanirdeśa` |
| 이 문서 | 단선근·업도의 성취와 업과 과의 관계 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.411–425; IV.80–96 |
| 이 문서의 대역 범위 | IV-07-001–IV-07-027 (27개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역 대조, 화자·부정·조건·열거·용어 검토 및 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-28 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-04-08"></a>

### 삽입용 머리말 — Yasomitra_Karmanirdesa_IV_08_업장무간업과보살행.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제4 분별업품(分別業品) · Karmanirdeśa |
| 대본의 실제 품명 | `IV karmanirdeśa` |
| 이 문서 | 업장·무간업과 보살의 수행 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.425–433; IV.97–115 |
| 이 문서의 대역 범위 | IV-08-001–IV-08-017 (17개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역 대조, 화자·부정·조건·열거·용어 검토 및 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-28 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-04-09"></a>

### 삽입용 머리말 — Yasomitra_Karmanirdesa_IV_09_복업사와보시계수.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제4 분별업품(分別業品) · Karmanirdeśa |
| 대본의 실제 품명 | `IV karmanirdeśa` |
| 이 문서 | 복업사와 보시·계·수의 공덕 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.433–440; IV.116–131 및 품말 |
| 이 문서의 대역 범위 | IV-09-001–IV-09-021 (21개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역 대조, 화자·부정·조건·열거·용어 검토 및 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-28 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

### 이 품의 정보 근거

- `chapter4_deliverables/Yasomitra_Karmanirdesa_IV_README_대본과편집안내.md`: 완료일·대본·범위·검토 방식.
- `chapter4_work/task_state.json`: 최종 완료 상태·저장 범위.
- `chapter4_work/part_plan.json`: 파일명·쪽수·대역 ID의 대응. 초기 계획 상태는 최종 완료 상태와 구별.
- 각 실제 번역문서의 머리말·첫끝 앵커 및 `chapter4_work/`의 문서별 검토 기록.

---

<a id="chapter-05"></a>

## 8. 제5 분별수면품(分別隨眠品)

**범어 통일 표제:** Anuśayanirdeśa  
**실제 대본 표제:** `V (anuśayanirdeśo nāma pañcamaṃ kośasthānam)`  
**품 전체 범위:** pp.441–511 · 본문 7문서 · 93대역 단위  
**품 전체 완료 정보:** 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록)

**범위·편집상 주의:**

- 품명부터 V.69cd와 품말까지 pp.441–511을 포함한다. 범어를 기본으로 하되 pp.504–507, V-07-002–007에는 제공본의 티베트어 전사문 대역이 포함된다.
- 제5품 전체를 예외 없이 범어만의 대역이라고 표시하지 않는다. 문서07에는 해당 언어 정보를 별도로 기재했다.
- 게송 번호는 제공 주석 전자본의 표지이다. 본론의 번호와 일치하지 않는 곳을 원문 누락이나 새 게송 수로 간주하지 않는다.

**실제 마지막 원문:** `ācāryayaśomitrakṛtāyām abhidharmakośavyākyāyām anuśayanirdeśo nāma paṃcamaṃ kośasthānaṃ samāptaṃ.`

### 문서별 적용값

| 대상 파일·삽입용 머리말 | 쪽수 | 대역 ID 첫–끝 | 단위 수 |
|---|---|---|---|
| [Yasomitra_Anusayanirdesa_V_01_수면의뜻과구십팔수면.md](#header-05-01) | 441–450 | V-01-001–V-01-014 | 14 |
| [Yasomitra_Anusayanirdesa_V_02_오견전도와만.md](#header-05-02) | 450–458 | V-02-001–V-02-010 | 10 |
| [Yasomitra_Anusayanirdesa_V_03_변행수면과소연계박.md](#header-05-03) | 458–468 | V-03-001–V-03-012 | 12 |
| [Yasomitra_Anusayanirdesa_V_04_삼세실유논쟁.md](#header-05-04) | 468–478 | V-04-001–V-04-012 | 12 |
| [Yasomitra_Anusayanirdesa_V_05_수면의소연과번뇌분류.md](#header-05-05) | 478–492 | V-05-001–V-05-016 | 16 |
| [Yasomitra_Anusayanirdesa_V_06_전수번뇌와번뇌의단절.md](#header-05-06) | 492–503 | V-06-001–V-06-016 | 16 |
| [Yasomitra_Anusayanirdesa_V_07_변지의성립과성취.md](#header-05-07) | 503–511 | V-07-001–V-07-013 | 13 |

<a id="header-05-01"></a>

### 삽입용 머리말 — Yasomitra_Anusayanirdesa_V_01_수면의뜻과구십팔수면.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제5 분별수면품(分別隨眠品) · Anuśayanirdeśa |
| 대본의 실제 품명 | `V (anuśayanirdeśo nāma pañcamaṃ kośasthānam)` |
| 이 문서 | 수면의 뜻과 구십팔수면의 분류 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.441–450; V.1–6 |
| 이 문서의 대역 범위 | V-01-001–V-01-014 (14개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역 대조, 화자·부정·조건·열거·용어 검토 및 난점 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-05-02"></a>

### 삽입용 머리말 — Yasomitra_Anusayanirdesa_V_02_오견전도와만.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제5 분별수면품(分別隨眠品) · Anuśayanirdeśa |
| 대본의 실제 품명 | `V (anuśayanirdeśo nāma pañcamaṃ kośasthānam)` |
| 이 문서 | 오견·전도·만의 해설 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.450–458; V.7–11 |
| 이 문서의 대역 범위 | V-02-001–V-02-010 (10개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역 대조, 화자·부정·조건·열거·용어 검토 및 난점 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-05-03"></a>

### 삽입용 머리말 — Yasomitra_Anusayanirdesa_V_03_변행수면과소연계박.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제5 분별수면품(分別隨眠品) · Anuśayanirdeśa |
| 대본의 실제 품명 | `V (anuśayanirdeśo nāma pañcamaṃ kośasthānam)` |
| 이 문서 | 변행수면·소연·선악성과 계박 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.458–468; V.12–24 |
| 이 문서의 대역 범위 | V-03-001–V-03-012 (12개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역 대조, 화자·부정·조건·열거·용어 검토 및 난점 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-05-04"></a>

### 삽입용 머리말 — Yasomitra_Anusayanirdesa_V_04_삼세실유논쟁.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제5 분별수면품(分別隨眠品) · Anuśayanirdeśa |
| 대본의 실제 품명 | `V (anuśayanirdeśo nāma pañcamaṃ kośasthānam)` |
| 이 문서 | 삼세실유에 관한 논쟁 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.468–478; V.25–28 |
| 이 문서의 대역 범위 | V-04-001–V-04-012 (12개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역 대조, 화자·부정·조건·열거·용어 검토 및 난점 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-05-05"></a>

### 삽입용 머리말 — Yasomitra_Anusayanirdesa_V_05_수면의소연과번뇌분류.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제5 분별수면품(分別隨眠品) · Anuśayanirdeśa |
| 대본의 실제 품명 | `V (anuśayanirdeśo nāma pañcamaṃ kośasthānam)` |
| 이 문서 | 수면의 소연 관계와 번뇌의 여러 분류 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.478–492; V.29–44 |
| 이 문서의 대역 범위 | V-05-001–V-05-016 (16개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역 대조, 화자·부정·조건·열거·용어 검토 및 난점 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-05-06"></a>

### 삽입용 머리말 — Yasomitra_Anusayanirdesa_V_06_전수번뇌와번뇌의단절.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제5 분별수면품(分別隨眠品) · Anuśayanirdeśa |
| 대본의 실제 품명 | `V (anuśayanirdeśo nāma pañcamaṃ kośasthānam)` |
| 이 문서 | 전·수번뇌와 번뇌의 단절 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.492–503; V.45–62 |
| 이 문서의 대역 범위 | V-06-001–V-06-016 (16개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역 대조, 화자·부정·조건·열거·용어 검토 및 난점 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-05-07"></a>

### 삽입용 머리말 — Yasomitra_Anusayanirdesa_V_07_변지의성립과성취.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제5 분별수면품(分別隨眠品) · Anuśayanirdeśa |
| 대본의 실제 품명 | `V (anuśayanirdeśo nāma pañcamaṃ kośasthānam)` |
| 이 문서 | 변지의 성립·성취·획득과 상실 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.503–511; V.63–69 및 품말 |
| 이 문서의 대역 범위 | V-07-001–V-07-013 (13개 논리적 대역 단위) |
| 언어·형식 | 원문·한국어 대역 (범어 및 제공본의 티베트어 전사 구간 포함) |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역 대조, 화자·부정·조건·열거·용어 검토 및 난점 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

### 이 품의 정보 근거

- `chapter5_deliverables/Yasomitra_Anusayanirdesa_V_README_대본과편집안내.md`: 완료일·대본·범위·검토 방식.
- `chapter5_work/task_state.json`: 최종 완료 상태·저장 범위.
- `chapter5_work/part_plan.json`: 파일명·쪽수·대역 ID의 대응. 초기 계획 상태는 최종 완료 상태와 구별.
- `chapter5_deliverables/Yasomitra_Anusayanirdesa_V_완료와재개기록.md`: 완료일, 문서별 시작·끝과 범위.
- 각 실제 번역문서의 머리말·첫끝 앵커 및 `chapter5_work/`의 문서별 검토 기록.

---

<a id="chapter-06"></a>

## 9. 제6 분별현성품(分別賢聖品)

**범어 통일 표제:** Pudgalamārganirdeśa  
**실제 대본 표제:** `VI (pudgalamārganirdeśo nāma ṣaṣṭhaṃ kośasthānam)`  
**품 전체 범위:** pp.513–609 · 본문 9문서 · 123대역 단위  
**품 전체 완료 정보:** 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록)

**범위·편집상 주의:**

- 품명부터 VI.83 주석과 품말까지 pp.513–609를 포함한다. 뒤의 p.610 공백면은 포함하지 않는다.
- 전자본에 VI.29·VI.76이라는 독립 번호 표지가 없다는 사실과 해당 위치의 본문 유무를 구별한다.

**실제 마지막 원문:** `ācāryayaśomitrakṛtāyāṃ sphuṭārthāyām abhidharmakośavyākhyāyāṃ ṣaṣṭhaṃ kośasthānaṃ samāptaṃ.`

### 문서별 적용값

| 대상 파일·삽입용 머리말 | 쪽수 | 대역 ID 첫–끝 | 단위 수 |
|---|---|---|---|
| [Yasomitra_Pudgalamarganirdesa_VI_01_사성제와이제.md](#header-06-01) | 513–524 | VI-01-001–VI-01-018 | 18 |
| [Yasomitra_Pudgalamarganirdesa_VI_02_수행준비와부정관입출식념염주.md](#header-06-02) | 524–532 | VI-02-001–VI-02-012 | 12 |
| [Yasomitra_Pudgalamarganirdesa_VI_03_순결택분과순해탈분.md](#header-06-03) | 532–541 | VI-03-001–VI-03-011 | 11 |
| [Yasomitra_Pudgalamarganirdesa_VI_04_현관과견도의성자.md](#header-06-04) | 541–550 | VI-04-001–VI-04-012 | 12 |
| [Yasomitra_Pudgalamarganirdesa_VI_05_예류와일래.md](#header-06-05) | 550–557 | VI-05-001–VI-05-009 | 9 |
| [Yasomitra_Pudgalamarganirdesa_VI_06_불환의유형과잡수정려.md](#header-06-06) | 558–568 | VI-06-001–VI-06-014 | 14 |
| [Yasomitra_Pudgalamarganirdesa_VI_07_아라한과사문과법륜.md](#header-06-07) | 568–582 | VI-07-001–VI-07-015 | 15 |
| [Yasomitra_Pudgalamarganirdesa_VI_08_아라한의종성과퇴실.md](#header-06-08) | 582–597 | VI-08-001–VI-08-017 | 17 |
| [Yasomitra_Pudgalamarganirdesa_VI_09_도와보리분법증정해탈.md](#header-06-09) | 597–609 | VI-09-001–VI-09-015 | 15 |

<a id="header-06-01"></a>

### 삽입용 머리말 — Yasomitra_Pudgalamarganirdesa_VI_01_사성제와이제.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제6 분별현성품(分別賢聖品) · Pudgalamārganirdeśa |
| 대본의 실제 품명 | `VI (pudgalamārganirdeśo nāma ṣaṣṭhaṃ kośasthānam)` |
| 이 문서 | 사성제·삼고와 세속제·승의제 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.513–524; VI.1–4 |
| 이 문서의 대역 범위 | VI-01-001–VI-01-018 (18개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역·각주 대조 및 난점 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-06-02"></a>

### 삽입용 머리말 — Yasomitra_Pudgalamarganirdesa_VI_02_수행준비와부정관입출식념염주.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제6 분별현성품(分別賢聖品) · Pudgalamārganirdeśa |
| 대본의 실제 품명 | `VI (pudgalamārganirdeśo nāma ṣaṣṭhaṃ kośasthānam)` |
| 이 문서 | 수행의 준비·부정관·입출식념·염주 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.524–532; VI.5–17 |
| 이 문서의 대역 범위 | VI-02-001–VI-02-012 (12개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역·각주 대조 및 난점 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-06-03"></a>

### 삽입용 머리말 — Yasomitra_Pudgalamarganirdesa_VI_03_순결택분과순해탈분.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제6 분별현성품(分別賢聖品) · Pudgalamārganirdeśa |
| 대본의 실제 품명 | `VI (pudgalamārganirdeśo nāma ṣaṣṭhaṃ kośasthānam)` |
| 이 문서 | 순결택분과 순해탈분 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.532–541; VI.18–26 |
| 이 문서의 대역 범위 | VI-03-001–VI-03-011 (11개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역·각주 대조 및 난점 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-06-04"></a>

### 삽입용 머리말 — Yasomitra_Pudgalamarganirdesa_VI_04_현관과견도의성자.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제6 분별현성품(分別賢聖品) · Pudgalamārganirdeśa |
| 대본의 실제 품명 | `VI (pudgalamārganirdeśo nāma ṣaṣṭhaṃ kośasthānam)` |
| 이 문서 | 사성제의 현관과 견도의 성자 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.541–550; VI.27–34 |
| 이 문서의 대역 범위 | VI-04-001–VI-04-012 (12개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역·각주 대조 및 난점 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-06-05"></a>

### 삽입용 머리말 — Yasomitra_Pudgalamarganirdesa_VI_05_예류와일래.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제6 분별현성품(分別賢聖品) · Pudgalamārganirdeśa |
| 대본의 실제 품명 | `VI (pudgalamārganirdeśo nāma ṣaṣṭhaṃ kośasthānam)` |
| 이 문서 | 예류·일래와 재생의 한계 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.550–557; VI.35–37 |
| 이 문서의 대역 범위 | VI-05-001–VI-05-009 (9개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역·각주 대조 및 난점 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-06-06"></a>

### 삽입용 머리말 — Yasomitra_Pudgalamarganirdesa_VI_06_불환의유형과잡수정려.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제6 분별현성품(分別賢聖品) · Pudgalamārganirdeśa |
| 대본의 실제 품명 | `VI (pudgalamārganirdeśo nāma ṣaṣṭhaṃ kośasthānam)` |
| 이 문서 | 불환의 여러 유형과 잡수정려 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.558–568; VI.38–44 |
| 이 문서의 대역 범위 | VI-06-001–VI-06-014 (14개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역·각주 대조 및 난점 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-06-07"></a>

### 삽입용 머리말 — Yasomitra_Pudgalamarganirdesa_VI_07_아라한과사문과법륜.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제6 분별현성품(分別賢聖品) · Pudgalamārganirdeśa |
| 대본의 실제 품명 | `VI (pudgalamārganirdeśo nāma ṣaṣṭhaṃ kośasthānam)` |
| 이 문서 | 아라한의 성립·수도·사문과·법륜 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.568–582; VI.45–57 |
| 이 문서의 대역 범위 | VI-07-001–VI-07-015 (15개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역·각주 대조 및 난점 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-06-08"></a>

### 삽입용 머리말 — Yasomitra_Pudgalamarganirdesa_VI_08_아라한의종성과퇴실.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제6 분별현성품(分別賢聖品) · Pudgalamārganirdeśa |
| 대본의 실제 품명 | `VI (pudgalamārganirdeśo nāma ṣaṣṭhaṃ kośasthānam)` |
| 이 문서 | 아라한의 종성·퇴실 논쟁과 성자의 분류 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.582–597; VI.58–67 |
| 이 문서의 대역 범위 | VI-08-001–VI-08-017 (17개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역·각주 대조 및 난점 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-06-09"></a>

### 삽입용 머리말 — Yasomitra_Pudgalamarganirdesa_VI_09_도와보리분법증정해탈.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제6 분별현성품(分別賢聖品) · Pudgalamārganirdeśa |
| 대본의 실제 품명 | `VI (pudgalamārganirdeśo nāma ṣaṣṭhaṃ kośasthānam)` |
| 이 문서 | 도의 분류·보리분법·증정·해탈 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.597–609; VI.68–83 및 품말 |
| 이 문서의 대역 범위 | VI-09-001–VI-09-015 (15개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역·각주 대조 및 난점 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

### 이 품의 정보 근거

- `chapter6_deliverables/Yasomitra_Pudgalamarganirdesa_VI_README_대본과편집안내.md`: 완료일·대본·범위·검토 방식.
- `chapter6_work/task_state.json`: 최종 완료 상태·저장 범위.
- `chapter6_work/part_plan.json`: 파일명·쪽수·대역 ID의 대응. 초기 계획 상태는 최종 완료 상태와 구별.
- `chapter6_deliverables/Yasomitra_Pudgalamarganirdesa_VI_완료와재개기록.md`: 완료일, 문서별 시작·끝과 범위.
- 각 실제 번역문서의 머리말·첫끝 앵커 및 `chapter6_work/`의 문서별 검토 기록.

---

<a id="chapter-07"></a>

## 10. 제7 분별지품(分別智品)

**범어 통일 표제:** Jñānanirdeśa  
**실제 대본 표제:** `VII jñānanirdeśo nāma saptamaṃ kośasthānam`  
**품 전체 범위:** pp.611–661 · 본문 5문서 · 68대역 단위  
**품 전체 완료 정보:** 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록)

**범위·편집상 주의:**

- 품명부터 제7 구사처 결구까지 pp.611–661을 포함한다.
- 말미의 전자본 표지 순서는 VII.60ab → VII.59 → VII.60,61이다. 이 순서를 재배열하지 않는다.
- 실제 품말에 없는 sphuṭārthāyām·samāptam을 다른 품의 형식에 맞추어 보충하지 않는다.

**실제 마지막 원문:** `ācāryayaśomitrakṛtāyām abhidharmakośavyākhyāyāṃ saptamaṃ kośasthānaṃ.`

### 문서별 적용값

| 대상 파일·삽입용 머리말 | 쪽수 | 대역 ID 첫–끝 | 단위 수 |
|---|---|---|---|
| [Yasomitra_Jnananirdesa_VII_01_지인견과십지의정의.md](#header-07-01) | 611–618 | VII-01-001–VII-01-011 | 11 |
| [Yasomitra_Jnananirdesa_VII_02_타심지와행상소연.md](#header-07-02) | 618–631 | VII-02-001–VII-02-018 | 18 |
| [Yasomitra_Jnananirdesa_VII_03_지의성취와수습.md](#header-07-03) | 631–640 | VII-03-001–VII-03-011 | 11 |
| [Yasomitra_Jnananirdesa_VII_04_불타의불공덕.md](#header-07-04) | 640–651 | VII-04-001–VII-04-011 | 11 |
| [Yasomitra_Jnananirdesa_VII_05_무쟁원지무애해와신통.md](#header-07-05) | 651–661 | VII-05-001–VII-05-017 | 17 |

<a id="header-07-01"></a>

### 삽입용 머리말 — Yasomitra_Jnananirdesa_VII_01_지인견과십지의정의.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제7 분별지품(分別智品) · Jñānanirdeśa |
| 대본의 실제 품명 | `VII jñānanirdeśo nāma saptamaṃ kośasthānam` |
| 이 문서 | 지·인·견의 구별과 십지의 정의 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.611–618; VII.1–9 |
| 이 문서의 대역 범위 | VII-01-001–VII-01-011 (11개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역·각주 대조 및 난점 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-07-02"></a>

### 삽입용 머리말 — Yasomitra_Jnananirdesa_VII_02_타심지와행상소연.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제7 분별지품(分別智品) · Jñānanirdeśa |
| 대본의 실제 품명 | `VII jñānanirdeśo nāma saptamaṃ kośasthānam` |
| 이 문서 | 타심지의 논쟁·십육행상·지의 분류와 소연 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.618–631; VII.10–20 |
| 이 문서의 대역 범위 | VII-02-001–VII-02-018 (18개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역·각주 대조 및 난점 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-07-03"></a>

### 삽입용 머리말 — Yasomitra_Jnananirdesa_VII_03_지의성취와수습.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제7 분별지품(分別智品) · Jñānanirdeśa |
| 대본의 실제 품명 | `VII jñānanirdeśo nāma saptamaṃ kośasthānam` |
| 이 문서 | 지의 성취와 수습 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.631–640; VII.21–33 |
| 이 문서의 대역 범위 | VII-03-001–VII-03-011 (11개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역·각주 대조 및 난점 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-07-04"></a>

### 삽입용 머리말 — Yasomitra_Jnananirdesa_VII_04_불타의불공덕.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제7 분별지품(分別智品) · Jñānanirdeśa |
| 대본의 실제 품명 | `VII jñānanirdeśo nāma saptamaṃ kośasthānam` |
| 이 문서 | 불타의 불공덕 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.640–651; VII.34–40 |
| 이 문서의 대역 범위 | VII-04-001–VII-04-011 (11개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역·각주 대조 및 난점 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-07-05"></a>

### 삽입용 머리말 — Yasomitra_Jnananirdesa_VII_05_무쟁원지무애해와신통.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제7 분별지품(分別智品) · Jñānanirdeśa |
| 대본의 실제 품명 | `VII jñānanirdeśo nāma saptamaṃ kośasthānam` |
| 이 문서 | 무쟁·원지·무애해와 신통 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.651–661; VII.41–61 및 품말 |
| 이 문서의 대역 범위 | VII-05-001–VII-05-017 (17개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역·각주 대조 및 난점 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

### 이 품의 정보 근거

- `chapter7_deliverables/Yasomitra_Jnananirdesa_VII_README_대본과편집안내.md`: 완료일·대본·범위·검토 방식.
- `chapter7_work/task_state.json`: 최종 완료 상태·저장 범위.
- `chapter7_work/part_plan.json`: 파일명·쪽수·대역 ID의 대응. 초기 계획 상태는 최종 완료 상태와 구별.
- `chapter7_deliverables/Yasomitra_Jnananirdesa_VII_완료와재개기록.md`: 완료일, 문서별 시작·끝과 범위.
- 각 실제 번역문서의 머리말·첫끝 앵커 및 `chapter7_work/`의 문서별 검토 기록.

---

<a id="chapter-08"></a>

## 11. 제8 분별정품(分別定品)

**범어 통일 표제:** Samāpattinirdeśa  
**실제 대본 표제:** `VIII (samāpattinirdeśo nāmāṣṭamaṃ kośasthānam)`  
**품 전체 범위:** pp.663–695 · 본문 4문서 · 56대역 단위  
**품 전체 완료 정보:** 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록)

**범위·편집상 주의:**

- 품명부터 pp.663–695의 마지막 해설까지를 범위로 한다. 이 위치에는 별도의 저자 품말이 없다.
- 마지막 실제 문구는 iti bhāvasādhanam iti.이다. 제9품 뒤의 전서 권말에 나타나는 제8 구사처 결구와 위치를 혼동하지 않는다.
- 전자본에 VIII.12의 독립 표제가 없고 VIII.22 표제가 두 번 나오는 현상을 임의의 재번호화로 바꾸지 않는다.

**실제 마지막 원문:** `iti bhāvasādhanam iti.`

### 문서별 적용값

| 대상 파일·삽입용 머리말 | 쪽수 | 대역 ID 첫–끝 | 단위 수 |
|---|---|---|---|
| [Yasomitra_Samapattinirdesa_VIII_01_정려삼마지와무색정.md](#header-08-01) | 663–671 | VIII-01-001–VIII-01-015 | 15 |
| [Yasomitra_Samapattinirdesa_VIII_02_정려지와낙수논쟁.md](#header-08-02) | 671–677 | VIII-02-001–VIII-02-011 | 11 |
| [Yasomitra_Samapattinirdesa_VIII_03_등지의획득과삼삼마지.md](#header-08-03) | 677–686 | VIII-03-001–VIII-03-013 | 13 |
| [Yasomitra_Samapattinirdesa_VIII_04_사무량해탈승처변처와결송.md](#header-08-04) | 686–695 | VIII-04-001–VIII-04-017 | 17 |

<a id="header-08-01"></a>

### 삽입용 머리말 — Yasomitra_Samapattinirdesa_VIII_01_정려삼마지와무색정.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제8 분별정품(分別定品) · Samāpattinirdeśa |
| 대본의 실제 품명 | `VIII (samāpattinirdeśo nāmāṣṭamaṃ kośasthānam)` |
| 이 문서 | 정려·삼마지의 정의와 무색정 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.663–671; VIII.1–6 |
| 이 문서의 대역 범위 | VIII-01-001–VIII-01-015 (15개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역·각주 대조 및 난점 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-08-02"></a>

### 삽입용 머리말 — Yasomitra_Samapattinirdesa_VIII_02_정려지와낙수논쟁.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제8 분별정품(分別定品) · Samāpattinirdeśa |
| 대본의 실제 품명 | `VIII (samāpattinirdeśo nāmāṣṭamaṃ kośasthānam)` |
| 이 문서 | 정려지와 낙수의 해석 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.671–677; VIII.7–13 |
| 이 문서의 대역 범위 | VIII-02-001–VIII-02-011 (11개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역·각주 대조 및 난점 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-08-03"></a>

### 삽입용 머리말 — Yasomitra_Samapattinirdesa_VIII_03_등지의획득과삼삼마지.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제8 분별정품(分別定品) · Samāpattinirdeśa |
| 대본의 실제 품명 | `VIII (samāpattinirdeśo nāmāṣṭamaṃ kośasthānam)` |
| 이 문서 | 등지의 획득·전개와 삼삼마지 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.677–686; VIII.14–28 |
| 이 문서의 대역 범위 | VIII-03-001–VIII-03-013 (13개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역·각주 대조 및 난점 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-08-04"></a>

### 삽입용 머리말 — Yasomitra_Samapattinirdesa_VIII_04_사무량해탈승처변처와결송.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제8 분별정품(分別定品) · Samāpattinirdeśa |
| 대본의 실제 품명 | `VIII (samāpattinirdeśo nāmāṣṭamaṃ kośasthānam)` |
| 이 문서 | 사무량·해탈·승처·변처와 정법의 전승 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.686–695; VIII.29–43 및 마지막 해설 |
| 이 문서의 대역 범위 | VIII-04-001–VIII-04-017 (17개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 당시 사용한 세부 모델명·버전은 확인한 기록에서 미확인 |
| AI 대조 검토 | AI 작업 과정의 대조·검토 기록이 있음; 검토 단계의 세부 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역·각주 대조 및 난점 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

### 이 품의 정보 근거

- `chapter8_deliverables/Yasomitra_Samapattinirdesa_VIII_README_대본과편집안내.md`: 완료일·대본·범위·검토 방식.
- `chapter8_work/task_state.json`: 최종 완료 상태·저장 범위.
- `chapter8_work/part_plan.json`: 파일명·쪽수·대역 ID의 대응. 초기 계획 상태는 최종 완료 상태와 구별.
- `chapter8_deliverables/Yasomitra_Samapattinirdesa_VIII_완료와재개기록.md`: 완료일, 문서별 시작·끝과 범위.
- 각 실제 번역문서의 머리말·첫끝 앵커 및 `chapter8_work/`의 문서별 검토 기록.

---

<a id="chapter-09"></a>

## 12. 제9 파집아품(破執我品)

**범어 통일 표제:** Pudgalaviniścaya  
**실제 대본 표제:** `IX (pudgalaviniścayaḥ)`  
**품 전체 범위:** pp.697–723 · 본문 4문서 · 47대역 단위  
**품 전체 완료 정보:** 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록)

**범위·편집상 주의:**

- 실제 표제는 IX (pudgalaviniścayaḥ)이다. 문서의 통일 품명은 제9 파집아품이며, 요청문에 사용한 Ātmavādapratiṣedha를 대본 표제 대신 넣지 않는다.
- 파집아 논의 자체는 pp.697–722에서 끝난다. 이번 대역은 p.723의 전서 권말·결락 게송·저작 및 분량 기록·마지막 śubhaṃ까지 포함한다.
- IX-04-009는 제8 구사처에 연결된 파집아 논의의 종결이고 IX-04-010은 그 뒤 전서 권말이다. 이 둘을 구별한다.
- GPT-6 Astra Pro는 제9품 작업 직후 이 대화에서 안내된 총괄 모델명이다. 아래 표기는 그 대화 근거를 밝힌 것이며, 실행 로그나 모든 검토 에이전트의 모델 ID를 확인했다는 뜻은 아니다.

**실제 마지막 원문:** `śubhaṃ`

### 문서별 적용값

| 대상 파일·삽입용 머리말 | 쪽수 | 대역 ID 첫–끝 | 단위 수 |
|---|---|---|---|
| [Yasomitra_Pudgalaviniscaya_IX_01_해탈과보특가라의실유논쟁.md](#header-09-01) | 697–702 | IX-01-001–IX-01-013 | 13 |
| [Yasomitra_Pudgalaviniscaya_IX_02_경증과무기및윤회의상속.md](#header-09-02) | 703–710 | IX-02-001–IX-02-012 | 12 |
| [Yasomitra_Pudgalaviniscaya_IX_03_기억인식과승론의자아비판.md](#header-09-03) | 710–717 | IX-03-001–IX-03-012 | 12 |
| [Yasomitra_Pudgalaviniscaya_IX_04_행위업과보와무아논증의결구.md](#header-09-04) | 718–723 | IX-04-001–IX-04-010 | 10 |

<a id="header-09-01"></a>

### 삽입용 머리말 — Yasomitra_Pudgalaviniscaya_IX_01_해탈과보특가라의실유논쟁.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제9 파집아품(破執我品) · Pudgalaviniścaya |
| 대본의 실제 품명 | `IX (pudgalaviniścayaḥ)` |
| 이 문서 | 해탈과 보특가라의 실유 논쟁 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.697–702; 품명·해탈과 무아·실유와 가유·불과 땔감·인식의 구별 |
| 이 문서의 대역 범위 | IX-01-001–IX-01-013 (13개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 총괄 모델 안내명 GPT-6 Astra Pro (대화 내 안내 기준; 실행 로그 식별자 미확인) |
| AI 대조 검토 | 총괄의 원문 대조 및 별도 AI 검토 에이전트의 교차 검토; 개별 에이전트 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역·각주 대조 및 별도 AI 검토 에이전트의 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-09-02"></a>

### 삽입용 머리말 — Yasomitra_Pudgalaviniscaya_IX_02_경증과무기및윤회의상속.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제9 파집아품(破執我品) · Pudgalaviniścaya |
| 대본의 실제 품명 | `IX (pudgalaviniścayaḥ)` |
| 이 문서 | 경증과 무기 및 윤회의 상속 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.703–710; 오근·경증·중담경·무기·윤회와 과거생 |
| 이 문서의 대역 범위 | IX-02-001–IX-02-012 (12개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 총괄 모델 안내명 GPT-6 Astra Pro (대화 내 안내 기준; 실행 로그 식별자 미확인) |
| AI 대조 검토 | 총괄의 원문 대조 및 별도 AI 검토 에이전트의 교차 검토; 개별 에이전트 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역·각주 대조 및 별도 AI 검토 에이전트의 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-09-03"></a>

### 삽입용 머리말 — Yasomitra_Pudgalaviniscaya_IX_03_기억인식과승론의자아비판.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제9 파집아품(破執我品) · Pudgalaviniścaya |
| 대본의 실제 품명 | `IX (pudgalaviniścayaḥ)` |
| 이 문서 | 기억·인식과 승론의 자아 비판 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.710–717; 기억·재인·행위 문법·마음의 계기·승론의 실체와 속성 |
| 이 문서의 대역 범위 | IX-03-001–IX-03-012 (12개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 총괄 모델 안내명 GPT-6 Astra Pro (대화 내 안내 기준; 실행 로그 식별자 미확인) |
| AI 대조 검토 | 총괄의 원문 대조 및 별도 AI 검토 에이전트의 교차 검토; 개별 에이전트 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역·각주 대조 및 별도 AI 검토 에이전트의 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

<a id="header-09-04"></a>

### 삽입용 머리말 — Yasomitra_Pudgalaviniscaya_IX_04_행위업과보와무아논증의결구.md

```markdown
### 서지 및 번역·검토 이력

| 항목 | 내용 |
|---|---|
| 원저자 | 야쇼미뜨라(Yaśomitra) |
| 원전 | 『명료한 뜻풀이』(Sphuṭārthā Abhidharmakośavyākhyā) |
| 해당 품 | 제9 파집아품(破執我品) · Pudgalaviniścaya |
| 대본의 실제 품명 | `IX (pudgalaviniścayaḥ)` |
| 이 문서 | 행위·업과보와 무아 논증의 결구 |
| 직접 사용 대본 | Unrai Wogihara 편, Tokyo, 1932–1936에 근거한 사용자 제공 GRETIL TEI XML |
| 전자본 날짜 | 2020-07-31 (전자본 헤더 기재일) |
| 이 문서의 원문 범위 | Wogihara 쪽수 표지 pp.718–723; 아집·행위자·업의 종자와 이숙·결송·파집아 종결·전서 권말 |
| 이 문서의 대역 범위 | IX-04-001–IX-04-010 (10개 논리적 대역 단위) |
| 언어·형식 | 범어 원문·한국어 대역 |
| 번역 기획·기준 설정 | biwoom.github.io |
| AI 초고 번역 | OpenAI ChatGPT; 총괄 모델 안내명 GPT-6 Astra Pro (대화 내 안내 기준; 실행 로그 식별자 미확인) |
| AI 대조 검토 | 총괄의 원문 대조 및 별도 AI 검토 에이전트의 교차 검토; 개별 에이전트 모델명·버전 미확인 |
| 검토 기록의 범위 | 문서별 원문·번역·각주 대조 및 별도 AI 검토 에이전트의 교차 검토·구조 검증 기록. |
| 모델 세부 식별자 | API 모델 ID·고정 스냅숏·추론 설정 미확인 |
| 사람의 전수 감수 | 확인한 작업 기록에서 완료 이력 미확인 |
| 원고 상태 | 원문·한국어 대역 초고; 미결 독법은 해당 각주와 작업 기록을 따름 |
| 품 전체 초고 완료 정보 | 2026-11-29 (한국 표준시; 품 전체 초고 완료 기록) |
| 개별 문서 날짜 | 최초 작성일·완료일·최종 본문 수정일은 별도 명시 기록 미확인 |
| 번역문서의 개정 번호 | 기존 원고에 확정된 판 번호 미기록 |
| 서지·AI 정보 정리 기준일 | 2026-11-29 (번역 완료일 또는 본문 수정일과 구별) |

대본 서지와 전자본 정보: [GRETIL 원문](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm).
```

### 이 품의 정보 근거

- `chapter9_deliverables/Yasomitra_Pudgalaviniscaya_IX_README_대본과편집안내.md`: 완료일·대본·범위·검토 방식.
- `chapter9_work/task_state.json`: 최종 완료 상태·저장 범위.
- `chapter9_work/part_plan.json`: 파일명·쪽수·대역 ID의 대응. 초기 계획 상태는 최종 완료 상태와 구별.
- `chapter9_deliverables/Yasomitra_Pudgalaviniscaya_IX_완료와재개기록.md`: 완료일, 문서별 시작·끝과 범위.
- 각 실제 번역문서의 머리말·첫끝 앵커 및 `chapter9_work/`의 문서별 검토 기록.
- 제9품 완료 뒤의 이 대화에서 모델을 물은 질의와 GPT-6 Astra Pro라는 응답, 이어진 모델 표기 근거 설명. 이는 대화의 안내명이며 API 실행 로그와 구별된다.

---

<a id="update-rules"></a>

## 13. 실제 번역문서에 적용할 때의 편집 규칙

### 13.1 본문과 머리말의 변경 범위

이 문서를 이용한 편집은 제목 뒤에 서지·AI 이력을 추가하거나 기존 서지 문단과 통합하는 작업이다. 해당 작업으로 범어 원문·한국어 번역·각주 내용을 함께 수정하지 않는다. 본문 수정이 필요하면 대역 ID와 수정 근거를 별도 개정 이력에 남긴다.

제1·2품의 내부 목차와 제3품 이후의 별도 목차라는 기존 차이는 유지한다. 머리말을 추가하면서 상세목차나 대역 ID를 재번호화하지 않는다. 기존 edition·method·terms 각주가 제공하는 상세 근거도 유지한다.

### 13.2 날짜·판 번호를 갱신하는 방법

- 머리말 추가일은 ‘서지·AI 정보 갱신일’ 또는 개정 이력의 ‘서지 정보 추가’ 날짜로 기록한다.
- 초고 완료일은 현재 표의 확인된 값을 유지한다. 제1–3품의 정확한 날짜가 확인되면 당시 기록의 출처를 함께 추가한다.
- 기존 원고의 명시적 판 번호가 없으므로, 이 문서에 v1.0이 붙어 있다는 이유로 번역문서에도 v1.0을 소급하지 않는다.
- 원고에 새 개정 체계를 도입할 때에는 시작 기준을 명시한다. 저장 서비스의 내부 버전 번호를 학술 원고의 판 번호로 옮기지 않는다.
- 제4–9품의 품 전체 완료일을 각 분할 파일의 최초 작성일·최종 본문 수정일로 자동 입력하지 않는다.

### 13.3 AI 모델명이 나중에 확인되었을 때

확인 자료의 종류를 함께 기록한다. 실행 로그의 모델 ID, 당시 사용자 화면의 표시명, 당시 사용자의 확인, 대화 속 모델 안내는 각각 확인 수준이 다르다. 어떤 근거인지 밝히면서 해당 품·문서·단계의 ‘미확인’을 갱신한다.

제9품에 현재 남긴 GPT-6 Astra Pro 표기를 ‘고정 스냅숏 확인’으로 승격하거나 제1–8품 전체에 일괄 복사하지 않는다. 번역 모델과 검토 모델이 같은 것으로 확인되면 각 단계에 같은 명칭을 기재하고, 다른 모델이면 따로 적는다. Pro·Max·Ultra 등 문자열도 실제 기록의 항목에 따라 보존하며 임의의 API ID를 만들어 쓰지 않는다.

### 13.4 사람 감수 이력

사람의 전수 감수가 완료되었다면 ‘감수자·실제 범위·완료일’을 기재한다. 일부 대목에 대한 검토라면 대역 ID나 구간을 명시한다. 번역 기획이나 개별 피드백의 존재를 전수 감수 완료로 바꾸지 않고, 전수 감수 완료 기록이 없다는 것을 사람의 관여가 전혀 없었다는 뜻으로 쓰지도 않는다.

<a id="history-template"></a>

## 14. 후속 작업 이력 표

제1·2품의 학술 감수와 대중윤문에 기재한 모델명은 기획자가 제공한 표기다. 대괄호가 있는 행은 후속 작업의 입력 양식이다.

| 기록일 | 대상 품·파일·대역 ID | 작업 종류 | 수행 주체·모델 | 모델 확인 근거 | 실제 검토·수정 범위 | 원고 판 |
|---|---|---|---|---|---|---|
| 2026-11-29 | 제1 분별계품 | 2차 학술 감수 | GPT-6.2 ASTRA MAX | 기획자 제공 표기 | 서문부터 품말까지 177개 대역 재대조. [감수 현황](../translations/2nd-academic/chapter_01/감수현황.md) | 제1품 v0.3 |
| 2026-11-30 | 제2 분별근품 II-01-001–II-07-032 | 2차 학술 감수 | GPT-6.2 ASTRA MAX | 기획자 제공 표기 | 70절 247개 대역의 범어·한국어 대조와 문맥별 역어 검토. [차례와 판별 식별값](../translations/2nd-academic/chapter_02/감수현황.md) | 제2품 v0.1 |
| 2026-11-30 | 제1 분별계품 | 3차 대중윤문·대조 | GPT-6.2 ASTRA MAX | 기획자 제공 표기 | 177개 대역 윤문. [차례와 검토 범위](../translations/3rd-public/chapter_01/README.md) | 제1품 v0.2 |
| 2026-11-30 | 제2 분별근품 | 3차 대중윤문·대조 | GPT-6.2 ASTRA MAX | 기획자 제공 표기 | 247개 대역 윤문. [차례와 검토 범위](../translations/3rd-public/chapter_02/README.md) | 제2품 v0.1 |
| 2026-11-30 | 제3 분별세품 III-01-001–III-06-018 | 2차 학술 감수 | OpenAI Codex (GPT-6 계열) | 감수 세션의 도구 표시 | 58절 150개 대역 범어·한국어 대조, 53개 단위 판독주. [감수 현황과 인용판](../translations/2nd-academic/chapter_03/감수현황.md) | 제3품 v0.1 |
| 2026-12-01 | 제3 분별세품 III-01-001–III-06-018 | 3차 대중윤문·대조 | OpenAI Codex (GPT-6 계열) | 윤문 세션의 도구 표시 | 58절 150개 대역 윤문, 53개 판독주 대목 대조. [차례와 검토 범위](../translations/3rd-public/chapter_03/README.md#edition) | 제3품 v0.1 |
| 2026-12-01 | 제4 분별업품 IV-01-001–IV-09-021 | 2차 학술 감수 | OpenAI Codex (GPT-6.2 Sol) | 감수 세션의 모델 표시 | 130절·192개 대역 대조, 63개 단위의 65건 판독주. [감수 범위와 인용판](../translations/2nd-academic/chapter_04/감수현황.md) | 제4품 v0.1 |
| 2026-12-01 | 제4 분별업품 IV-01-001–IV-09-021 | 3차 대중윤문·대조 | OpenAI Codex (GPT-6 계열) | 윤문 세션에서 확인한 모델 계열 | 130절·192대역 윤문. 학술본의 판독주 65건과 용어주 8건을 연결하고, 두 한역을 대조한 용어주 8건과 후속 정오 12건을 덧붙였다. [차례와 확인 범위](../translations/3rd-public/chapter_04/README.md#edition) | 제4품 v0.1 |
| 2026-12-01 | 제5 분별수면품 V-01-001–V-07-013 | 2차 AI 학술 감수 | OpenAI Codex (GPT-6 계열) | 감수 세션에서 확인한 모델 계열 | 54절·93대역을 대조해 36대역의 역문을 고쳤다. 44대역에 판독주 60건을 달고 용어 15묶음을 두 한역과 대조했다. [차례·판과 인용 범위](../translations/2nd-academic/chapter_05/감수현황.md) | 제5품 v0.1 |
| 2026-12-01 | 제5 분별수면품 V-01-001–V-07-013 | 3차 AI 대중윤문 | OpenAI Codex (GPT-6 계열) | 윤문 세션에서 확인한 모델 계열 | 학술본 v0.1을 저본으로 54절·93대역을 윤문했다. 판독주 60건과 용어주 15건을 잇고, 비교표 7개와 독해 질문·풀이 14쌍을 실었다. [차례와 확인 범위](../translations/3rd-public/chapter_05/README.md#edition) | 제5품 v0.1 |
| 2026-12-01 | 제6 분별현성품 VI-01-001–VI-09-015 | 2차 AI 학술 감수 | OpenAI Codex (GPT-6 계열) | 감수 세션에서 확인한 모델 계열 | 63절·123대역을 대조해 51대역의 역문을 고쳤다. 63대역에 판독·대조주 78건을 달고 용어 14묶음을 두 한역과 대조했다. [차례·판과 인용 범위](../translations/2nd-academic/chapter_06/감수현황.md) | 제6품 v0.1 |
| 2026-12-01 | 제6 분별현성품 VI-01-001–VI-09-015 | 3차 AI 대중윤문·대조 | OpenAI Codex (GPT-6 계열) | 윤문 세션에서 확인한 모델 계열 | 2차 학술본 v0.1의 9개 원고·63절·123대역 전체를 윤문했다. 판독주 78건과 용어주 14건을 이었고, 학부생 시독·외부 전공자 감수는 미실시다. [저본·인용과 확인 범위](../translations/3rd-public/chapter_06/README.md#edition) | 제6품 v0.1 |
| 2026-12-02 | 제7 분별지품 VII-01-001–VII-05-017 | 2차 AI 학술 감수 | OpenAI Codex (GPT-6 계열) | 감수 세션에서 확인한 모델 계열 | 5개 원고·41절·68대역을 대조해 41대역의 역문을 고쳤다. 39대역에 판독·대조주 58건을 달고 용어 16묶음을 두 한역과 대조했다. [판과 인용 범위](../translations/2nd-academic/chapter_07/감수현황.md#edition) | 제7품 v0.1 |
| 2026-12-02 | 제7 분별지품 VII-01-001–VII-05-017 | 3차 AI 대중윤문·대조 | OpenAI Codex (GPT-6 계열) | 윤문 세션에서 확인한 모델 계열 | 학술본 v0.1의 5개 원고·41절·68대역 전체를 윤문했다. 판독·대조주 58건과 용어주 16건을 이었다. 학부생 시독과 외부 전공자 감수는 미실시다. [판·인용과 확인 범위](../translations/3rd-public/chapter_07/README.md#edition) | 제7품 v0.1 |
| 2026-12-02 | 제8 분별정품 VIII-01-001–VIII-04-017 | 2차 AI 학술 감수 | OpenAI Codex (GPT-6 계열) | 감수 세션에서 확인한 모델 계열 | 4개 원고·27절·56대역을 대조해 53대역의 역문을 고치고 3대역의 한자 병기를 정비했다. 41대역에 판독주 54건을 달고 17개 용어 묶음을 두 한역과 대조했다. [판과 인용 범위](../translations/2nd-academic/chapter_08/감수현황.md#edition) | 제8품 v0.1 |
| 2026-12-02 | 제8 분별정품 VIII-01-001–VIII-04-017 | 3차 AI 대중윤문·대조 | OpenAI Codex (GPT-6 계열) | 윤문 세션에서 확인한 모델 계열 | 학술본 v0.1의 4개 원고·27절·56대역을 윤문했다. 판독·대조주 54건과 용어주 17건을 이었다. 학부생 시독과 외부 전공자 감수는 미실시다. [판과 인용 범위](../translations/3rd-public/chapter_08/README.md#edition) | 제8품 v0.1 |
| 2026-12-02 | 제9 파집아품 IX-01-001–IX-04-010 | 2차 AI 학술 감수 | OpenAI Codex (GPT-6 계열) | 감수 세션에서 확인한 모델 계열 | 네 원고 47절·47대역 전수 대조. 35대역에 판독주 49건, 미결 독법 27건. 주요 용어 19묶음을 세친 본론의 두 한역과 대조했다. [판과 인용 범위](../translations/2nd-academic/chapter_09/감수현황.md#edition) | 제9품 v0.1 |
| 2026-12-02 | 제9 파집아품 IX-01-001–IX-04-010 | 3차 AI 대중윤문·대조 | OpenAI Codex (GPT-6 계열) | 윤문 세션에서 확인한 모델 계열 | 학술본 v0.1의 네 원고 47대역을 윤문하고 판독주 49건과 용어주 19건을 이었다. 한자 병기 정오 두 곳을 학술본 기록에 연결했다. 학부생 시독과 외부 전공자 감수는 미실시다. [판과 인용 범위](../translations/3rd-public/chapter_09/README.md#edition) | 제9품 v0.1 |
| [실제 일자] | [실제 대상] | 서지·AI 정보 추가 | [담당자 또는 AI] | [해당 근거] | 머리말 정보 추가 | [채택한 개정 번호] |
| [실제 일자] | [실제 대상] | AI 원문 대조 | [실제 모델명] | [실행 기록·화면·사용자 확인 등] | [검토 범위와 수정 단위] | [개정 번호] |
| [실제 일자] | [실제 대상] | 사람의 학술 감수 | [감수자] | 해당 없음 | [전편 또는 일부 범위] | [개정 번호] |

<a id="verification"></a>

## 15. 이번 정보 정리에서 확인한 범위

기존 본문 52개를 품별 기록과 연결하고 실제 파일명·제목·쪽수·첫끝 대역 ID를 확인했다. 제1–3품은 이관 기록의 날짜 의미를, 제4–9품은 편집 안내와 최종 완료 기록을 확인했다. 원천 XML의 실제 아홉 품 표제와 끝을 확인하여 제8품의 마지막 해설과 제9품의 전서 권말을 구별했다.

특정 모델명의 유무는 확보된 번역·작업·이관 기록의 범위에서 확인했다. 본문 내용 전체를 이번에 다시 번역하거나 새 학술 감수를 수행한 것은 아니다. 원고의 기존 완료 기록을 정리하는 작업과 번역의 모든 해석을 새로 확정하는 작업을 구별한다.

이 문서에 수록한 52개 삽입용 머리말은 원래 번역문서별 정보에서 생성했으며 파일별 대응과 내부 목차 연결을 확인했다. 기존 번역·원천자료는 변경하지 않았다.
