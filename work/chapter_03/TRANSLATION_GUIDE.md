# 제3 분별세품 번역 공통 지침

## 작업·형식
- 사용자가 요청한 것은 제3품 전체 대역. 각 맡은 ID를 어구·예증·열거·문법 논쟁까지 빠짐없이 번역한다. 요약이나 해설로 대체하지 않는다.
- 제1·2품의 학술적 ~다체를 유지. 인용 표제는 ‘…라고 하였다’. 문답은 [문]·[답], 명확할 때 [세친]·[야쇼미뜨라]·[비바사사] 등. 익명 타설을 학파에 임의 귀속하지 않는다.
- 본문에는 추가 연구해설을 두지 않는다. 필요한 교감·화자·논점은 note 각주로 기록한다. 확인한 병행문과 문맥상 추정을 구별한다.
- original 코드블록의 범어 원문 → 한국어 번역문. 원문 조립은 루트가 한다. 원문을 임의로 교정하지 않는다. 전자본 의심 독법은 원형과 번역에서 읽은 형식을 각주에 적는다.
- vistaraḥ, pūrvavat, yāvat 등은 대본 자체의 인용 생략 지시이므로 그대로 옮긴다. 생략된 문장을 창작하지 않는다.
- 번역문서 내부에 목차를 작성하지 않는다. 전체 상세목차는 마지막에 별도 문서.
- 현재 문서 완성·저장 후 루트가 다음 문서를 지정한다. 후속 문서를 먼저 번역하지 않는다.
- JSON 배열로 저장: 각 항목 {id,title,speaker,translation,note}. source 필드는 불필요. translation에는 문단 간 \n\n 사용. note는 짧되 중요한 이문/화자/논점 보존. 맡은 ID 전부 확인하고 비어있는 번역 없이 저장. 3–5개 단위마다 체크포인트.

## 기존 용어
prajñā 혜; jñāna 지; saṃskṛta 유위; asaṃskṛta 무위; sāsrava 유루; anāsrava 무루; kliṣṭa 염오; akliṣṭa 불염오; kuśala 선; akuśala 불선; avyākṛta 무기; nivṛtāvyākṛta 유부무기; anivṛtāvyākṛta 무부무기.
skandha 온; āyatana 처; dhātu 계; rūpa 색; varṇa 현색; saṃsthāna 형색; avijñapti 무표/무표색; vijñapti 표; mahābhūta 대종; upādāyarūpa 소조색; paramāṇu 극미.
citta 심/마음; caitta·caitasika 심소; citta-viprayukta-saṃskāra 심불상응행; āśraya 소의; ālambana 소연; saṃprayoga 상응; sahabhū 구유; saṃtāna 상속; pravāha 흐름.
anuśaya 수면(隨眠); anuśerate 수증(隨增); nidrā 잠; avidyā 무명; moha 치/무명(기존 문맥에 맞춤); akliṣṭājñāna 불염오무지.
pratisaṃkhyānirodha 택멸; apratisaṃkhyānirodha 비택멸; visaṃyoga 이계; apratigha 무대; upātta 집수.
indriya 근; manas 의근; jīvitendriya 명근; sukha 낙; duḥkha 고; saumanasya 희; daurmanasya 우; upekṣā 사; vedanā 수.
vitarka 심(尋); vicāra 사(伺); cetanā 사(思); śruta/cintā/bhāvanāmayī prajñā 문/사/수소성혜; upapattipratilambhika 생득.
prāpti 득; aprāpti 비득; pratilambha 획득; samanvāgama 성취; sabhāgatā 동분; nikāyasabhāga 중동분; asaṃjñisamāpatti 무상정; nirodhasamāpatti 멸진정; āsaṃjñika 무상과.
jāti 생; sthiti 주; jarā 이(유위사상), 노(노사 등); anityatā 멸(유위사상), 무상(일반); nāmakāya 명신; padakāya 구신; vyañjanakāya 문신.
kāraṇahetu 능작인; sahabhūhetu 구유인; sabhāgahetu 동류인; saṃprayuktakahetu 상응인; sarvatragahetu 변행인; vipākahetu 이숙인.
hetupratyaya 인연; samanantarapratyaya 등무간연; ālambanapratyaya 소연연; adhipatipratyaya 증상연; vipākaphala 이숙과; niṣyandaphala 등류과; visaṃyogaphala 이계과; puruṣakāraphala 사용과(士用果); adhipatiphala 증상과.
naiṣyandika 등류; aupacayika 소장양; vipākaja 이숙생; āsrava 누(漏).
Vaibhāṣika 비바사사; Sautrāntika 경량부; Dārṣṭāntika 비유자/비유논사; Vātsīputrīya 독자부; Vaiśeṣika 승론; Sāṃkhya 수론; Guṇamati 덕혜; Vasumitra 세우; Saṃghabhadra 중현; Dharmatrāta 법구; ācārya 논사; bhadanta 대덕; āyuṣmat 구수; Śāriputra 사리자; Ānanda 아난.
niyāmāvakrānti 정성이생에 들어감. ‘정성리생’으로 쓰지 않는다.

## 제3품 적용상 주의
- 중유 부정자 nikāyāntarīya는 ‘다른 부파 사람들’. 근거 없이 경량부로 특정하지 않는다.
- 오취(pañca gati)이며 임의로 육도에 바꾸지 않는다.
- antarābhava 중유; upapattibhava 생유; pūrvakālabhava 본유; maraṇabhava 사유(死有). caturbhava 사유(四有)와 구별.
- bhavāgra 유정(有頂)은 sattva 유정(有情)과 구별하여 한자를 병기. punarbhava 후유(제2품 용례). ābhāsvara 극광정천, tuṣita 도사다천, nirmāṇarati 낙변화천, Uttarakuru 북구로주.
- sattvaloka 유정세간; bhājanaloka 기세간; pratītyasamutpāda 연기; pratītyasamutpanna 연이생; nāmarūpa 명색; sparśa 촉; mana-upavicāra 의근행.
- 구유인과 동류인, 동시에 성립하는 조건과 시간에 따라 이어지는 상속을 혼동하지 않는다.
- 품말 승론 비판은 영원한 극미와 부분과 별개인 전체(avayavin) 등에 대한 논쟁이다. 불교의 극미설 전체를 부정한다는 해설을 덧붙이지 않는다.
- 대본의 마지막 명시적 표제는 III.98, 99. 임의로 III.100–102 번호를 추가하지 않는다.

## 자료
- 범어 대본: project_sources/13-Yasomitra-Sphutartha-Wogihara-GRETIL.xml (HTML은 같은 계열 전사본)
- 문체: [제1품 상세목차](../../translations/chapter_01/Yasomitra_Dhatunirdesa_I_00_상세목차.md), Yasomitra_Indriyanirdesa_II_*.md
- 세친 범한대조: project_sources/11-md
- 현장역: project_sources/12-T29n1558.xml; 진제역: project_sources/18-T29n1559.xml
- 중현: project_sources/20-T29n1562.xml
- 제1품만 담은 1918년판을 제3품 판면 근거로 사용하지 않는다.

## 추가 통일 사항
- kalala 갈랄람; arbuda 알부담; peśī 폐시; ghana 건남; praśākhā 발라사구.
- bimba 본질(本質: 비치는 원래 형상); pratibimba 영상(影像). upādāna는 색의 인과 문맥에서 질료인, 취(取)의 번뇌 문맥과 구별.
- antarāparinirvāyin 중반열반자; upapadyaparinirvāyin 생반열반자; anabhisaṃskāraparinirvāyin 무행반열반자; sābhisaṃskāraparinirvāyin 유행반열반자; ūrdhvasrotas 상류자.
- amṛtadhātu 감로계; ākāra 행상; liṅga 표지; nimitta 상(相); pratighasaṃjñā 유대상(有對想); nānātvasaṃjñā 종종상(種種想); dharmacchanda 법에 대한 의욕.

- 인명 통일: Śrīlāta 실리라타; Bhagavadviśeṣa 바가바드비셰샤.
- kāmaguṇa 묘욕(妙欲); aṅga 연기 문맥에서 지(支), bhavāṅga 유지(有支).
