# 원천자료·서지·근거의 우선순위

## 1. 이관된 자료와 그 지위

이 문서는 ‘자료가 있다’, ‘그 자료를 읽었다’, ‘그 자료로 특정 독법을 확인했다’를 구별합니다. 2026-11-28 이관 당시의 목록과 원본 해시는 [SOURCE_INVENTORY.json](https://github.com/biwoom/yasomitra_sphutartha/blob/a519913298487fa8d41c04e5a785b6057932ffb3/references/SOURCE_INVENTORY.json)에 있다. 당시 경로는 이관 시점의 표기이며, 현행 원천자료는 [agents/sources/](../agents/sources/)에 둔다.

| 자료 | 현재 용도 | 판단할 때의 주의 |
|---|---|---|
| [야쇼미뜨라 GRETIL XML](../agents/sources/gretil/Yasomitra-Sphutartha-Wogihara-GRETIL.xml) | 범어 원문 대본 | 의심스러운 전사는 원문란에 보존하고 번역의 판단을 각주에 표시합니다. |
| [같은 계열 HTML](../agents/sources/gretil/Yasomitra-Sphutartha-Wogihara-GRETIL.html) | 열람·검색 보조 | XML과 HTML이 일치해도 독립된 두 판본의 일치를 뜻하지 않습니다. |
| [세친 범한대조 자료](../agents/sources/parallel/Abhidharmakosa_Sanskrit_Chinese_parallel.md) | 본송·자주와 한역 대응 확인 | 야쇼미뜨라의 주석과 세친의 자주를 구별합니다. 전사 계통과 편집자의 개입은 추가 서지 확인이 필요합니다. |
| CBETA 한역 9종 | 직접 병행문, 논쟁 맥락, 용어 및 중국 주석 비교 | 번역·주석 계열의 차이를 고려하며, 범어 철자의 독립 교정본으로 취급하지 않습니다. |
| 티베트어 PDF·XHTML | 향후 비교 연구의 보조자료 | 직접 대응 구절을 찾고 서명을 식별한 뒤 인용합니다. 제공 파일명만으로 독립 증인·특정 번역자라고 단정하지 않습니다. |
| 초기 A.2–A.5 및 I 원문 추출본 | 초기 연구의 범위와 편집 이력 확인 | 현재 대본과 같거나 같은 계열에서 파생된 자료입니다. 독립 판본이 아닙니다. |
| 앞선 품별 총론·개요 | 질문과 연구 구도의 회복 | 생성된 연구 자료이며 원전의 문구를 대신하는 근거로 쓰지 않습니다. 오류가 있으면 원전에 따라 수정합니다. |

## 2. 주 대본

현재 사용한 서지는 **Yaśomitra, Sphuṭārthā Abhidharmakośavyākhyā, ed. Unrai Wogihara, Tokyo, 1932–1936**입니다. 전자본의 입력·교정 정보와 이용 조건은 제공된 XML/HTML의 머리말에서 확인할 수 있습니다. 기존 대역의 서지 각주는 입력자 Seishi Karashima, 교정자 Siglinde Dietz(pp.1–440)와 Klaus Wille(pp.441–723)를 기록합니다.

- [GRETIL TEI 기반 열람본](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_yazomitra-sphuTArthA-abhidharmakozavyAkhyA.htm)
- [GRETIL 기존 열람 주소](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/6_sastra/3_phil/buddh/yabhkvyu.htm)

제1품 대역은 서명·서문부터 품말까지 pp.1–91, 제3품은 품명부터 품말까지 pp.253–344를 다룹니다. 품의 범위는 원본의 실제 표지와 품말로 확인합니다. 제3품 마지막 명시적 게송 표제는 III.98, 99이며 그 이후의 긴 주석과 품말도 포함했습니다. 이 표제 뒤 내용을 원문 근거 없이 III.100–102로 재번호화하지 않습니다.

오기하라 인쇄 본문과 편자의 교감주를 대조한다. W의 같은 판면에서 찾은 글자와 독립 판본·사본에서 확인한 이문은 각각 자료명을 적는다. OCR은 위치를 찾는 데 사용하고 의미가 달라지는 활자와 관련 교감주는 직접 읽는다. [W 1권 스캔](https://prajnaquest.fr/downloads/BookofDzyan/Sanskrit%20Buddhist%20Texts/abhidharmakosa_vyakhya_vol_1_1932.pdf) · [W 2권 스캔](https://prajnaquest.fr/downloads/BookofDzyan/Sanskrit%20Buddhist%20Texts/abhidharmakosa_vyakhya_vol_2_1936.pdf)

다른 범어 판본과 사본은 판본·사본 기호, 쪽·행 또는 엽·면·행, 실제 어형과 알려진 계통 관계를 기록한다. 교감주에서 확인한 사본 독법은 W 교감주로 인용한다. 1918년판은 제1품, 라 발레 푸생의 해당 연구는 제3품의 대응 범위에서 사용한다. 야쇼미뜨라 주석의 티베트역은 데르게판 D 4092 등에서 권·엽·앞뒷면·행과 직접 확인한 뜻을 적는다. 그 번역이 지지하는 뜻과 추정한 범어 형태를 구별한다. 자료 입수일과 해당 구절 직접 대조일을 구별한다. [교토대 소장 범어 사본](https://rmda.kulib.kyoto-u.ac.jp/item/rb00032066) · [제1품 1918년판](https://www.orientalstudies.ru/eng/index.php?Itemid=&option=com_publications&pub=1069) · [제3품 비교 자료](https://www.persee.fr/doc/marb_0775-3233_1914_num_6_1_3954)

## 3. 한역 및 한문 주석의 구별

아래 서명과 저자·역자 표시는 이관된 각 XML의 titleStmt 및 author에서 확인한 것입니다.

| 번호 | 서명 | 저자·역자 또는 주석자 | 로컬 파일·열람 |
|---|---|---|---|
| T1545 | 『아비달마대비바사론』 阿毘達磨大毘婆沙論 | 오백대아라한 등 조, 현장 역 | [XML](../agents/sources/cbeta/T27n1545.xml) · [CBETA](https://cbetaonline.dila.edu.tw/zh/T1545) |
| T1558 | 『아비달마구사론』 阿毘達磨俱舍論 | 세친 조, 현장 역 | [XML](../agents/sources/cbeta/T29n1558.xml) · [CBETA](https://cbetaonline.dila.edu.tw/zh/T1558) |
| T1559 | 『아비달마구사석론』 阿毘達磨俱舍釋論 | 세친 조, 진제 역 | [XML](../agents/sources/cbeta/T29n1559.xml) · [CBETA](https://cbetaonline.dila.edu.tw/zh/T1559) |
| T1560 | 『아비달마구사론본송』 阿毘達磨俱舍論本頌 | 세친 조, 현장 역 | [XML](../agents/sources/cbeta/T29n1560.xml) · [CBETA](https://cbetaonline.dila.edu.tw/zh/T1560) |
| T1562 | 『아비달마순정리론』 阿毘達磨順正理論 | 중현 조, 현장 역 | [XML](../agents/sources/cbeta/T29n1562.xml) · [CBETA](https://cbetaonline.dila.edu.tw/zh/T1562) |
| T1563 | 『아비달마장현종론』 阿毘達磨藏顯宗論 | 중현 조, 현장 역 | [XML](../agents/sources/cbeta/T29n1563.xml) · [CBETA](https://cbetaonline.dila.edu.tw/zh/T1563) |
| T1821 | 『구사론기』 俱舍論記 | 보광 | [XML](../agents/sources/cbeta/T41n1821.xml) · [CBETA](https://cbetaonline.dila.edu.tw/zh/T1821) |
| T1822 | 『구사론소』 俱舍論疏 | 법보 | [XML](../agents/sources/cbeta/T41n1822.xml) · [CBETA](https://cbetaonline.dila.edu.tw/zh/T1822) |
| T1823 | 『구사론송소』 俱舍論頌疏 | 원휘 | [XML](../agents/sources/cbeta/T41n1823.xml) · [CBETA](https://cbetaonline.dila.edu.tw/zh/T1823) |

현장역 『구사론』의 제8–12권은 제3 분별세품의 병행 범위입니다. 실제 인용은 T번호뿐 아니라 권·쪽·단·행을 기록합니다. CBETA 웹 페이지가 동적으로 로딩되어 본문을 읽지 못한 경우, URL만 열었다는 이유로 ‘웹에서 확인’했다고 쓰지 않습니다. 제공 XML에서 확인했다면 그 경로와 lb 표지를 근거로 남깁니다.

초고의 각주에 남은 당시 경로 `project_sources/11-md`는 현행 [세친 본론 범한 대조](../agents/sources/parallel/Abhidharmakosa_Sanskrit_Chinese_parallel.md)를 가리킨다. 과거 경로와 행은 작업 이력으로 보존한다. 현행 위치에서 인용할 문장을 다시 확인한다.

## 4. 권오민역과 티베트어 자료에 관한 범위

사용자는 현장역과 권오민역의 주요 용어 관용을 출발점으로 요청했습니다. 따라서 기존 대역의 용어와 실제 제공 한역 자료는 계승하되, 이 꾸러미에 권오민역 전체가 별도 검증 가능한 파일로 들어 있다고 주장하지 않습니다. 필요한 특정 구절을 직접 대조할 수 있는 판본이 있을 때만 권·쪽과 실제 문구를 기록합니다.

제공 `zkz149003EPUB.xhtml`은 티베트어 문서이며 단순히 파일명이 알려진 상태에서 한국어 번역본으로 식별해서는 안 됩니다. PDF `Chim-Jampelyang-Ornament-W1KG15593.pdf`도 표제·저자·대응 위치를 확인한 후 사용합니다. 티베트 주석서의 대응 문장이 야쇼미뜨라의 독립 범어 이문인 것처럼 서술하지 않습니다.

<a id="evidence"></a>

## 5. 근거의 확신도

다음 표지를 감수 기록에 사용합니다.

| 표지 | 의미 | 허용되는 서술 |
|---|---|---|
| E1 | 현재 대본에서 직접 확인 | ‘제공 범어본은 이렇게 읽힌다.’ |
| E2 | 본송·자주 또는 다른 번역의 직접 병행문 확인 | ‘이 병행문은 이 해석을 지지한다.’ |
| E3 | 독립 판본·판면·필사본 또는 별도 전승 직접 대조 | 확인한 판본과 위치를 특정하여 이문을 제시 |
| E4 | 문법·논증·문맥에서 추론 | ‘문맥상 이렇게 읽는 것으로 보았다.’ |
| E5 | 이전 대화·개요·주석의 주장만 확인 | ‘이전 작업은 이렇게 설명했으나 재대조가 필요하다.’ |

E2 또는 E4만으로 E3의 확정 교감을 주장하지 않습니다. 현재 전자본의 오탈자를 발견해도 저자의 원문을 복원했다고 단정하지 않습니다. 다수설·소수설은 실제 문헌의 귀속에 따라 구별하고, 익명 논사를 현대 학계의 정설만으로 특정 학파에 배당하지 않습니다.

## 6. 초기 파일과 현재 대역의 범위 차이

초기 I 원문 XML의 ‘500요소’와 현재 완역의 ‘500요소’는 같은 시작과 끝을 가리키지 않습니다. 초기 추출본은 전체 대본 body1–500, 완역은 body0–499를 대상으로 합니다. 앞쪽의 서명 포함 여부와 끝의 p.92 blank 포함 여부가 다릅니다. 범어 내용의 대조와 경계 확인 없이 숫자만으로 같은 범위라고 판단하지 않습니다. 초기 목차의 A–G 체계와 완역의 A–D 체계도 구별합니다. 자세한 이력은 [연구 이력](01_RESEARCH_HISTORY.md)에 있습니다.

## 7. 재사용·공개 시 확인

제공 원문 파일에서 서지·권리·이용 조건을 확인한다. 공개 배포나 사이트 게재는 각 자료의 조건을 확인한 뒤 진행한다.
