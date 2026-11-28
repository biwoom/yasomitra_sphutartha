# 07. 로컬 검증·추출 도구

## 실행 환경과 범위

이 문서의 도구 세 개와 테스트는 **Python 3.10 이상 및 표준 라이브러리**만 사용한다. 별도 패키지 설치, 계정 로그인, 네트워크 접속은 필요하지 않다. `python` 명령이 없는 환경에서는 설치된 Python의 명령명인 `python3` 등을 사용한다. 아래 예시는 이 이관 패키지의 최상위 폴더에서 실행한다.

도구는 독립된 명령줄 프로그램이다. 특정 실행 환경이 문서를 자동으로 읽거나, 스킬을 자동 인식하거나, 병렬 작업자를 제공한다고 전제하지 않는다. 이전 작업에 사용된 작성 스크립트 전체를 이 도구들이 대신하는 것도 아니다.

## 1. 이관 패키지 검증

```sh
python -B scripts/verify_package.py --report reports/verification.json
```

패키지 바깥에서 실행할 때는 첫 인수에 패키지 폴더를 지정할 수 있다.

```sh
python -B path/to/package/scripts/verify_package.py path/to/package
```

검증기는 번역 파일을 수정하지 않는다. 결과는 표준 출력에 JSON으로 표시하며, `--report`를 지정했을 때만 별도 보고서를 작성한다. 패키지 내부의 보고서 저장 위치는 `reports/` 아래로 제한하여 원문·번역·스크립트·manifest를 잘못 덮어쓰지 않게 한다.

### 실제로 검사하는 사항

| 검사 | 기준과 범위 |
|---|---|
| 파일 무결성 | `references/PACKAGE_MANIFEST.json`에 등록된 상대경로, SHA-256, 바이트 수, 중복·누락 파일을 검사한다. |
| 파일 목록 | manifest에 없고 명시적으로 제외되지도 않은 파일을 보고한다. 경로 이름은 NFC로 비교하며 동등한 파일명의 충돌을 보고한다. Finder의 .DS_Store와 Python이 생성하는 `__pycache__`와 `.pyc`는 실행 부산물이므로 제외한다. |
| 원문 단위 | `all_source_units.json`과 각 `segment_*_source.json` 또는 `part_*_source.json`의 ID·본문·순서를 대조한다. |
| 번역 단위 | 번역 JSON의 ID 누락·중복·추가, `title`·`speaker`·`translation`·`note`의 빈값을 검사한다. 번역 파일의 나열 순서 대신 명시된 ID를 기준으로 결합한다. |
| 이 스냅숏의 수량 | 제1품 177개, 제2품 247개, 제3품 150개를 기대 수량으로 사용한다. |
| XML 범위 | 제공 XML의 실제 품명과 저자 품말을 다시 찾아 `source_blocks.json`의 블록·순서·텍스트를 대조한다. 이 비교는 공백만 정규화한다. |
| 원문 정돈 | 원문 블록을 대역 단위와 비교할 때만 `[Tib. …]`와 `Abhidh-k-vy` 쪽수 표지를 덜고 공백을 정돈한다. 어휘·부정어·철자·구두점은 바꾸지 않는다. 각 단위가 지정한 블록에 실제로 포함되는지도 검사한다. |
| Markdown 대응 | 세 품의 `original` 코드블록을 읽어 원문 JSON과 대조한다. 한국어 본문도 번역 JSON과 공백 정규화 후 비교한다. |
| 제1–3품 형식 | 574개 단위와 574개 `original` 블록의 대응을 검사한다. 닫히지 않은 코드블록이나 원문 표지가 잘못된 경우도 보고한다. |
| 각주 | 참조와 정의의 누락·중복·미사용 정의, 단위별 각주의 JSON 본문 및 화자 표기와의 대응을 검사한다. |
| 목차와 링크 | 번역문서 안의 상대 파일 링크와 명시적 HTML 앵커를 검사한다. 각 품의 별도 목차가 절·단위 순서와 일치하는지, 제3품 TOC JSON의 ID·앵커·순서가 맞는지도 검사한다. 외부 URL의 접속 가능 여부는 확인하지 않는다. |

제1품의 `source_blocks.json`에 있는 일부 게송은 XML의 앞뒤 개행이 이미 정돈되어 있다. 따라서 XML과 블록 JSON 사이에서도 공백만 정규화하며, 원문 파일의 바이트 무결성은 별도로 SHA-256으로 검사한다.

### 결과와 종료 코드

| 종료 코드 | 뜻 |
|---:|---|
| `0` | 선택한 검사들이 통과했다. `mode`와 `limitations`를 함께 읽어야 한다. |
| `1` | 하나 이상의 검증 오류가 있다. `errors`의 `code`·`path`·`message`를 확인한다. |
| `2` | 명령 인수나 실행·읽기 문제 등으로 검증을 정상 완료하지 못했다. |

`status: checks_passed`는 기계적으로 검사한 항목들의 통과만 뜻한다. **번역 의미의 정확성, 화자 판단의 타당성, 교학 해석, 교감 제안의 옳음을 검증했다는 뜻이 아니다.** 예를 들어 Markdown에서 `na` 또는 ‘않는다’가 빠지면 JSON과의 문자 불일치로 찾을 수 있다. 그러나 JSON과 Markdown에 같은 오역이 들어 있다면 이 비교만으로는 발견할 수 없다.

또한 manifest는 전자서명이 아니다. 파일과 manifest의 해시를 함께 고치면 새로운 기준이 되므로, 수정 전후의 차이는 사람이 검토해야 한다. 오류를 없애기 위해 무조건 현재 파일의 해시로 manifest를 갱신하지 않는다.

### manifest 작성 전의 구조 검사

```sh
python -B scripts/verify_package.py --structure-only
```

이 옵션은 JSON·XML·Markdown·각주·목차를 검사하지만 **manifest의 해시·크기·파일 목록 검사는 생략**한다. 보고서는 `mode: structure_only`, 통과하면 `status: structure_checks_passed`로 표시하며 생략한 검사를 한계에 명시한다. 최종 이관 확인에는 manifest 작성 후의 일반 검증도 실행한다.

manifest의 `files`는 `{path, sha256, size_bytes, kind}` 객체의 배열이다. `path`는 패키지 루트 기준의 상대경로이며 절대경로나 `..`를 사용하지 않는다. SHA-256은 64자리 16진 문자열, `size_bytes`는 음이 아닌 정수이다. manifest 자신의 경로는 자체 해시 대상에서 제외한다. 실행 때마다 달라지는 보고서는 예를 들어 다음과 같이 제외한다.

```json
"excluded_paths": [
  "reports/verification.json",
  "reports/unit_tests.txt"
]
```

원문·번역 JSON과 Markdown을 검사 대상에서 빼기 위한 용도로 이 목록을 확대하지 않는다.

후속 개정에서 단위 수를 실제로 변경했다면 검토 기록을 남기고 기대 수량을 명시적으로 바꿀 수 있다.

```sh
python -B scripts/verify_package.py --expected-count III=151
```

이 옵션은 수량 기준만 바꾼다. 새로운 문서 형식이나 후속 품의 편집 규칙을 자동으로 검증기에 추가하는 기능은 아니다.

## 2. 제공 XML에서 품 전체 추출

먼저 실제 파일에서 찾아지는 경계를 읽는다. 이 명령은 파일을 생성하지 않는다.

```sh
python -B scripts/extract_chapter.py sources/gretil/Yasomitra-Sphutartha-Wogihara-GRETIL.xml --list
```

예를 들어 제4품은 다음과 같이 새 폴더에 추출한다.

```sh
python -B scripts/extract_chapter.py sources/gretil/Yasomitra-Sphutartha-Wogihara-GRETIL.xml --chapter IV --output-dir work/extracted_IV
```

`--chapter 4`도 같은 뜻이다. 제3품에서 사용한 블록 번호를 다른 품에 재사용하지 않는다. 추출기는 매번 다음 증거를 확인한다.

1. 실제 품명과 로마숫자 표제. 제1품의 두 문단으로 분리된 표제, 제4품의 짧은 `IV karmanirdeśa`, 제7품의 괄호 없는 표제도 처리한다.
2. 해당 품의 서수와 일치하는 야쇼미뜨라 저자 품말.
3. 첫 번째로 관찰되는 게송 표제의 품 번호와 품명의 일치.
4. 다음 품명 전에 품말이 하나만 있는지 여부.

조건을 충족하지 못하거나 경계가 중복되면 임의의 범위를 선택하지 않고 중단한다. 출력 범위는 **품명부터 대응하는 저자 품말까지**이다. 제1품에서는 바로 앞의 독립된 책 제목도 알아보아 함께 포함한다. 품말과 다음 품명 사이의 빈 쪽 표지·기타 문구는 `following_material_not_included`에 기록한다. 마지막 품 뒤의 서지·축원 문구도 이 방식으로 보고한다. 별도 제9품이 확인되지 않았는데 임의로 새 품을 만들지 않는다.

### 생성되는 네 파일

| 파일 | 내용 |
|---|---|
| `source_blocks.json` | 기존 작업 자료와 같은 블록 배열. 관찰된 XML 자식 인덱스, 태그, 쪽수 표지, 범어 텍스트를 포함한다. |
| `chapter.txt` | 선택된 블록의 원문 텍스트. 티베트어 대조 위치와 쪽수 표지를 덜지 않는다. |
| `chapter.xml` | 원본 TEI 헤더와 선택된 품의 body를 담은 XML. XML을 재직렬화하므로 원본 부분의 바이트 복사본은 아니다. |
| `extraction_report.json` | 실제 표제·품말, 시작/끝 인덱스, 관찰된 첫/마지막 게송 표제, 제외된 뒤 문구, 입력 파일의 추출 전후 SHA-256, 출력 파일 해시. |

쪽수는 XML의 인쇄면 표지에서 읽은 값이며 독립 판면 대조를 뜻하지 않는다. `--force` 없이 기존 출력 파일을 덮어쓰지 않는다. `--force`를 써도 입력 XML을 출력으로 덮어쓰는 것은 금지한다. 번역 단위를 자동 분할하거나, 새 게송 번호를 부여하거나, 기존 번역 파일을 수정하지 않는다.

이 추출은 **제공된 전자본의 확인 가능한 경계 안에서 본문을 옮기는 작업**이다. 모든 필사본·독립 판본에 비추어 빠짐이 없음을 증명하지 않으며, 전자본 내부의 결락이나 오독을 자동 교정하지도 않는다.

## 3. 최소 회귀 테스트

```sh
python -B -m unittest discover -s scripts/tests -v
```

테스트는 임시 폴더에 작은 모형 패키지를 만들며 실제 번역 파일을 바꾸지 않는다. 정상 패키지, 번역 ID 누락·중복, 범어·한국어 부정어가 빠진 문자 변경, 각주 정의 손상, 목차 앵커 손상, manifest 해시 불일치, 이동한 품 경계와 품말 불일치, 입력 덮어쓰기 방지를 확인한다. 문서 생성 도구의 원문·번역 보존, ID 누락·중복 거부를 더하여 이들 검사에 한글 파일명·Finder 메타데이터와 목차 중복 검사를 더해 전체 14개 테스트를 구성했다. 부정어 테스트는 **문자 변경 검출**을 시험하며 번역 의미를 판정하는 테스트가 아니다.

로그를 남기려면 `reports/`가 존재하는 상태에서 다음과 같이 실행할 수 있다.

```sh
python -B -m unittest discover -s scripts/tests -v > reports/unit_tests.txt 2>&1
```

테스트 통과와 실제 패키지 검증 통과는 서로 다르다. 테스트가 통과한 뒤에도 실제 이관 폴더에 대해 `verify_package.py`를 실행해야 한다.


## 4. 이미 작성한 번역 JSON에서 새 문서 생성

`build_document.py`는 제공된 번역문을 형식에 맞게 출력합니다. 번역을 자동 생성하거나 원문을 교정하는 도구가 아닙니다. 메타데이터 템플릿을 복사하여 실제 대본·범위로 채운 뒤 새 출력 폴더를 사용합니다.

```sh
python3 -B scripts/build_document.py \
  --source work/chapter_03/part_01_source.json \
  --translations work/chapter_03/part_01_a_translation.json work/chapter_03/part_01_b_translation.json work/chapter_03/part_01_c_translation.json work/chapter_03/part_01_d_translation.json \
  --metadata work/document_metadata.json \
  --output work/revised_III/01.md \
  --toc-output work/revised_III/00_TOC.md
```

위 `work/document_metadata.json`은 예시 경로이며 미리 `templates/document_metadata.template.json`을 복사해 내용을 채워야 합니다. 템플릿의 대괄호 문구를 실제 서지로 오인하지 않습니다. 새 원문 목록과 번역 목록을 넘기면 다른 문서도 같은 형식으로 만들 수 있습니다. 목록의 ID가 정확히 일치해야 하며 누락·중복·빈 필드는 오류입니다.

생성물은 원문 `original` 코드블록과 번역·각주가 있는 MD, 별도 목차 MD, 문서 검증 JSON입니다. 본문에는 목차를 넣지 않습니다. 원문 회수 결과와 각주 대응은 출력 전에 검사합니다. 기존 출력은 `--overwrite`를 명시하지 않으면 덮어쓰지 않고, 입력 파일을 출력으로 덮어쓰는 일은 허용하지 않습니다.

이 도구는 기존 제1–3품의 글자·표제·서지 각주를 그대로 재현하는 복제기가 아닙니다. 새 개정판 또는 후속 번역을 만들 때 쓰는 일반 출력 도구입니다. 출력의 절·앵커 체계가 기존 문서와 다를 수 있으므로 현재 스냅숏의 검증기를 새 편집 형식에 그대로 적용해 통과를 약속하지 않습니다. 기존 판을 고칠 때는 내용·ID·각주와 연결 문서를 함께 검토합니다. 실제 품 전체의 상세목차는 문서별 목차를 통합하여 별도로 검증해야 합니다.
