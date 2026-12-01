# 로컬 검수 도구

저장소 루트에서 Python 3.10 이상으로 실행한다. 스크립트는 표준 라이브러리를 쓰며 로컬의 GRETIL XML과 Markdown을 읽는다.

## 품 범위 확인

```sh
python3 agents/scripts/extract_chapter.py --list
python3 agents/scripts/extract_chapter.py --chapter V --output-dir agents/work/chapter_05/source
```

`--list`는 제1–9품의 경계와 실제로 찾은 첫·마지막 게송 표지를 출력한다. 추출은 `chapter.xml`, `chapter.txt`, `source_blocks.json`, `extraction_report.json`을 생성한다. 보고서에는 경계 근거와 XML의 SHA-256이 있다. 추출 위치는 아직 존재하지 않는 디렉터리로 지정한다. 제8품은 제9품 표제 앞의 마지막 문구까지, 제9품은 전서 권말까지 확인한다. 제9품의 경계는 산문 표제와 끝말로 찾는다.

원문 추출 로직을 수정한 뒤에는 다음 명령으로 제8·9품 경계와 기존 출력 보존을 재검사한다.

```sh
python3 -m unittest discover -s agents/scripts
```

## 번역본 구조 확인

```sh
python3 agents/scripts/check_project.py corpus
python3 agents/scripts/check_project.py corpus --chapter IV --stage public
python3 agents/scripts/check_project.py links
python3 agents/scripts/check_project.py links translations/2nd-academic/chapter_04
shasum -a 256 -c agents/checksums/draft-current.sha256
shasum -a 256 -c agents/checksums/academic-current.sha256
```

- `corpus`는 전체 초고의 범어를 GRETIL과 대조하고 감수·윤문 원고가 있는 품의 대역 순서와 원문 보존, 내용 유무, 각주 참조와 윤문본의 같은 ID 연결을 검사한다. 대조 사본에서는 공백과 대본의 위치 표지를 제외한다. 단위 안 번역문의 의미는 [단계별 지침](workflow.md)에 따라 확인한다.
- `--stage academic`은 초고와 학술본까지, `--stage public`은 그 품의 세 판을 함께 읽는다. 전체 품을 대상으로 한 명령은 차례와 범위가 갖춰지면 실행한다. 편집 중인 파일의 로컬 연결만 다시 검사하려면 `links`에 파일이나 폴더를 준다.
- `links`는 저장소의 Markdown과 연구 시범 HTML의 로컬 대상·앵커를 확인한다. 원전의 `#L숫자`는 파일의 줄 위치로 검사한다. 외부 문헌의 출전과 인쇄판, 표·접힌 풀이의 실제 렌더링은 문헌과 지면을 직접 확인한다.
- 종료값 0은 구조 확인 통과, 1은 검출된 문제, 2는 실행·입력 문제다. 원문 첫 불일치 문자 위치나 링크·앵커를 확인한 뒤 다시 실행한다.
- SHA-256은 사용한 파일을 식별한다. [고정판과 현재 파일의 식별값](../checksums/README.md)을 참조한다.
