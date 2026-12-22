# 품질 재검수 인수인계서

작성일: 2026-12-22. 마지막 작업은 25순위 Occultism. 새 세션이 24순위 검토나 26순위부터 이어서 할 수 있게 지금 상태와 문서에 흩어져 있던
요령을 모았어요. 규칙은 `AGENTS.md`, 순서와 절차는 [재검수 계획](QUALITY_REREVIEW_PLAN.md)이 원본이고, 다르면 그쪽을 따라요.

## 1. 새 세션에서 할 말

> docs/QUALITY_REREVIEW_HANDOFF.md 읽고 26순위 Immersive Engineering 재검수 시작해줘. 끝나면 게임에 적용하고 바뀐 부분 예시도 보여줘.

다음 순위도 숫자와 이름만 바꿔 쓰면 돼요. 24순위를 이을 때는 "24순위 차원·보스 6종 재검수 이어서 해줘"라고 하면 돼요.

## 2. 지금 상태

- 단계 B(7~17순위) 검수, 1~9순위 재점검, 단계 C의 18순위 Silent Gear, 19순위 Just Dire Things, 20순위 Ars Nouveau 계열, 21순위 Iron's Spells 계열, 22순위 The Twilight Forest, 23순위 Ice and Fire, 25순위 Occultism이 끝났고 모두 게임에 적용했어요.
- 최신 배포판은 8.1-stable.21이에요. 17순위와 재점검까지 들어 있고, **18~23·25순위와 사용자 의견 반영(`녹은 ~`, `석류석`)은 아직 배포 전**이에요.
  다음 배포판(stable.22)은 사용자가 만들자고 할 때만 만들어요.
- **24순위는 하다가 멈췄어요.** 워커 초안까지 나왔고 오케스트레이터 검토와 반영은 안 됐어요. 자세한 것은 4장에 있어요.
- 26순위부터는 시작하지 않았어요. 범위 파일도 만들지 않았어요.
- 사용자가 게임 화면에서 확인할 곳: 인벤토리 왼쪽 위 톱니바퀴(FTB Library), 탐험가의 나침반 구조물 이름, Mekanism Ponder 화면,
  Sophisticated Storage 장식 테이블의 부위 이름, Tempad 지식 투사기 설명, Lootr 발전 과제,
  Pipez 반전 필터의 `제외:`, XNet의 `중지 조건` 설명, 텔레포트 패드 이동 대상의 `더 비욘드`,
  Silent Gear 장비 툴팁과 특성 설명, Just Dire Things 안내서의 시간 지팡이 페이지(깨져 있던 `#text`를 고침),
  Ars Nouveau 마도서의 문양 설명, 낡은 공책, 방어구 세트와 포탑 이름, Iron's Spells 주문 설명과 사망 메시지,
  The Twilight Forest의 발전 과제와 도움말, 탐험 수첩,
  Ice and Fire의 드래곤 정보 화면과 지휘봉 메시지, 현수막 이름, 퀘스트 챕터,
  Occultism의 정령 사전(책 본문의 줄바꿈과 아이템 이름), 의식 메시지, 이계나무 가구 이름.
- 사용자에게 의견을 물어 둔 이름: 지도의 `환경 생물`(Ambient), `무너진 The Aether 차원문`, 배낭의
  `재입고 업그레이드`(Restock), Tombstone의 `은밀함`(Discretion)·`교란`(Diversion)·`마력이 스며든 다이아몬드`(Impregnated
  Diamond), Functional Storage의 `가져오기`·`내보내기 업그레이드`와 `설정 도구`, `채석기 플러스`, Building Gadgets 2의 `찌그러뜨리기`,
  Silent Gear의 `가죽 자투리`·`낚시 릴과 바늘`·`반지 몸통`, Just Dire Things의 `점액`(Goo)·`벌목`·`전리품 텔레포트`·`업그레이드: 비어 있음`,
  Ars Nouveau 계열의 `등급`(Tier), `~ 수호자`(~guard), `대지술사`, `잿불술사`, `공급형`(Depositor), `카리아의 원진`, `워롤로`, `소환 후유증`,
  `바구니 무늬`(Basketweave), Iron's Spells의 `참나무 피부`(Oakskin), `그림자 보행자`, `약제사`, `소환술사`,
  `주머니 차원`, `귀환`(Recall), `비전`(Arcane), `아홉의 지팡이`, The Twilight Forest의 `불타는 ~`(Fiery), `지팡이`(Scepter), `퀘스트 숫양`,
  `우르 가스트`, `유령 투구`(Phantom Helmet), `달벌레`, `지하 벽돌`(Underbrick),
  Ice and Fire의 `공포의 ~`(Dread), `드래곤 대장간`(Dragonforge), `드래곤 탐지기`(Dragon Seeker), `드래곤 지휘봉`, `괴물 도감`(Bestiary),
  `해류 수호자`(Tide Guardian), `히포캄푸스 철썩이`, `감전된 ~`(Crackled),
  Occultism의 `이계석`·`이계나무`(예전 `내세~`), `제물 그릇`, `차원 갱도`(예전 `차원 수갱`), `동물 기름`(Tallow), `분쇄꾼`·`제련꾼`·`결정화꾼`,
  `저편`(The Other Place), `풀려난 ~`(Unbound), 한국어로 바꾼 마법진 이름(`아비아르의 원` 등).
  답이 오면 되돌리거나 유지해요.

## 3. 다음 할 일

| 차례 | 계열 | 분량 | 참고 |
|---:|---|---|---|
| 1 | 24순위 차원·보스 6종 이어서 | 재검수 계획 3장 | 아래 4장. 워커 초안 검토부터 |
| 2 | 26순위 Immersive Engineering | 언어 1,952키, 퀘스트 245키 | 설명서 본문 포함. 아래 4장 |
| 3 | 단계 C의 나머지(27순위부터) | 재검수 계획 3장 | 한 계열씩, 사용자가 시작을 말할 때 |
| 따로 | Ice and Fire 괴물 도감 본문 81개 | 약 63KB | 한국어가 없어 새로 번역할 일. 사용자가 하자고 할 때만 |

한 번에 한 계열만 하고 보고한 뒤 멈춰요. 사용자가 계열마다 결과를 보고 고칠 곳을 정해요.

## 4. 다음 계열을 시작할 때 알아 둘 것

24순위 차원·보스 6종을 이을 때

- 워커 결과는 `working/quality_rereview/dimensions/`(커밋 안 됨), 메모와 대조 자료는 `temp/rereview/dimensions/`, 준비 스크립트는
  `temp/rereview/dim_*.py`에 있어요. 산출물에는 아직 아무것도 반영하지 않았어요.
- 범위 파일의 기준 커밋은 `83287934`예요. 25순위가 고친 파일과 겹치는지 먼저 확인해요.
- 8장의 24순위 줄(Aether `각반`, Eternal Starlight와 Undergarden의 `벽`)도 함께 고쳐요.

26순위부터 새로 시작할 때

- 재점검이 아니라 **첫 재검수**예요. 범위 파일과 대조 자료부터 만들어요. 기준 커밋은 시작할 때의 HEAD로 적어요.
- 병합 스크립트는 `temp/rereview/occ_orch.py`(이름 대응표 + 워커 분할본 + 보정)를 본떠요. 보정은 `occ_fix.py`처럼 바꿀 곳과 바꿀 말을
  적은 스크립트로 만들면 다시 돌릴 수 있어요.
- 이름을 먼저 대응표로 정해 스크립트로 바꾸고 문장만 워커에게 맡기면 표기가 거의 섞이지 않아요. 같은 영어가 여러 곳에 나오면 한 워커에게 묶어요.
- 범위 파일의 `status`가 `completed`가 아니면 안정판 검증이 `기준 output과 검증 해시가 달라요`로 멈춰요. 반영한 뒤 바꾸고 돌려요.
- 퀘스트는 숫자까지 원문과 같아야 해요. 원문에 숫자가 없으면 `1층` 대신 `첫째 층`처럼 써요.

## 5. 사용자가 정한 기준

`AGENTS.md`와 용어집에 모두 들어 있어요. 특히 자주 걸리는 것만 적어요.

- 모드에 원래 있던 한국어도 봐주지 않고 심사해요. 틀림, 안 통함, 어색함, 겹침이면 고치고, 품질이 비슷하면 원래 이름을 둬요
  (`폭발내성`, `깎여나간`).
- 설명·조건·수치는 `~니다/~하세요`, 농담·혼잣말·말 걸기만 `~요`예요. 원문이 농담이면 재치 있게 푼 기존 표현을 유지해요.
- 사용자가 직접 정한 이름은 되돌리지 않아요: `녹은 ~`(Molten, `노심 용융`만 예외), `석류석`(Garnet), `활기찬`(Vibrant), `반응로`(Draconic), `마나` 셀, `수맥봉`, `허용 목록/차단 목록`,
  `저장소 링크`(Storage Link)와 `저장소 커넥터`(Storage Connector), `업그레이드: 생산성 알파` 형식, BaBee와 나무 품종 원문, 벌 이름의 영어 병기, `마법 부여 베이스`.
- 사용자가 "답변만"이라고 하면 파일을 바꾸지 않아요. 추천안을 말하고 고치라는 말을 기다려요.
- 완료 보고 끝에는 `원문 / 기존 / 수정 / 바꾼 이유` 표를 영역별로 붙이고, 되돌릴지 판단할 이름을 따로 적어요. 쉬운 말로 짧게 써요.

## 6. 게임 적용 순서

재검수 계획에는 자세히 없던 부분이에요. 배포판을 만들지 않고 게임에만 적용할 때의 순서예요.

1. 수정본을 `--write-output`으로 반영하고 범위 파일의 `status`를 `completed`로 바꿔요. 예전 계열 수정본에 같은 키가 있으면 새 값으로
   맞춰요. 검증기가 수정본과 산출물이 같은지 봐요.
2. 검증 세 가지를 동시에, 백그라운드로 돌려요. 7장의 `fastverify.py`가 있으면 같은 검사를 약 1분에 끝내요.

   ```bash
   python scripts/verify_quality_rereview.py
   python scripts/verify_stable_release.py --version 8.1 --no-write
   python temp/rereview/diag.py    # STATUS passed [] 가 정상
   ```

3. 자바가 꺼져 있는지 확인해요. 켜져 있으면 적용을 미루고 보고해요.
4. 게임 파일이 직전 커밋의 산출물과 같은지 확인해요(`temp/rereview/pp_pre.py`). 이 스크립트는 새로 만든 파일을 목록에 넣지 않으니
   `temp/rereview/pp_paths.txt`에 경로를 직접 더해요.
5. 퀘스트를 바꿨는데 게임이 언어 파일을 `ko_kr.snbt_merged`로 합쳐 두었다면, 직전 커밋 산출물을 `temp/rereview/head_out`에 풀고
   `temp/rereview/de_refresh.py`로 내용이 같은지 확인한 뒤 진행해요.
6. `python scripts/apply_translations.py --dry-run --path <경로>...`로 대상이 맞는지 보고, `--dry-run`을 빼고 적용해요.
   결과 JSON의 `unexpected_changes`가 비어 있어야 해요. 백업은 `temp/backups/`에 자동으로 생겨요.
7. 적용 결과 JSON을 파일로 저장해 `python scripts/refresh_route_audits.py <파일>`을 돌리고, 저장소와 게임 파일을 바이트로 비교한 뒤
   2번 검증을 다시 돌려요.
8. 보고서, 재검수 계획의 진행 현황과 계열별 기록, `PLAN.md`, 용어집을 갱신하고 커밋한 뒤 바로 push해요.

배포판을 만들 때는 `scripts/verify_stage1_translation.py`의 배포 목록 5곳과 `scripts/verify_stable_release.py`의 목록, `release.json`,
`pack.mcmeta`를 새 번호로 바꾸고, `docs/releases/`에 안내를 쓴 뒤 지난 안내는 `docs/archive/releases/`로 옮겨요(안의 상대 링크도 한 단계 깊게).
그다음 `fastverify.py release`와 `cumulative`, 이어서 `fastverify.py package`로 ZIP을 만들어요. 안내에는 내부 순위를 쓰지 않고
"자주 쓰는 모드의 어색한 문장 정상화"처럼 쉬운 말로 적어요.

KubeJS 문구를 바꿀 때는 만드는 스크립트의 대응표도 같이 고쳐요: Ponder와 Mekanism 툴팁은 `scripts/build_mekanism_extras.py`,
`tooltips.js`·`RecipeViewer.js`·`CustomAdditions.js`는 `scripts/build_atmgear_kubejs.py`. Ponder는 언어 파일
`assets/kubejs/lang/ko_kr.json`의 `kubejs.ponder.*` 값이 화면에 나와요.

## 7. 이 컴퓨터에만 있는 임시 도구

`temp/`는 Git에 올라가지 않아요. 지워져도 작업은 할 수 있고, 있으면 빨라요. 모두 저장소 루트에서 `PYTHONUTF8=1`로 실행해요.

| 파일(`temp/rereview/`) | 하는 일 |
|---|---|
| `jar_lang.json` | 모드 JAR의 영어(`EN`)와 내장 한국어(`KO`)를 모드별로 모은 자료. 팩 버전이 바뀌면 다시 만들어야 함 |
| `pp_find.py` | 언어·퀘스트·용어집을 한 번에 읽어 두고 이름이 쓰인 곳을 빠르게 찾음 |
| `ui_diff.py <모드>` | 워커 수정본을 원문·기존·수정·사유로 나란히 보여 줌. 안의 계열 이름을 바꿔 씀 |
| `ui_keep.py <모드,모드>` | 유지한 키의 번역투 검사와 무작위 표본. 안의 계열 이름을 바꿔 씀 |
| `pp_pre.py`, `pp_paths.txt` | 적용 전 게임 파일 확인과 적용 경로 목록 |
| `diag.py`, `de_refresh.py` | 전체 검증 진단, 합쳐진 퀘스트 파일 확인 |
| `fastverify.py`, `fastgit.py` | 6장 2번의 검증 세 가지를 같은 검사 그대로 더 빨리 돌림(모드 검증 5개를 동시에 실행). `fastverify.py cumulative`, `stable`, `diag`를 동시에 실행 |
| `verify_all.sh <이름>` | 검증 세 가지를 동시에 돌리고 결과만 요약(약 80초) |
| `apply_family.sh <이름>` | 자바 확인, `pp_paths.txt` 적용, 바이트 비교, 감사 갱신을 한 번에 함 |
| `fam_diff.py <계열> <모드>`, `fam_qdiff.py <계열> <챕터>`, `fam_keep.py <계열> <모드>` | `ui_diff.py`·`ui_keep.py`를 계열 이름을 받게 고친 것(언어·퀘스트 수정 비교, 유지 키 점검) |
| `fam3.py <계열> <모드> <__NN 또는 ->`, `josa.py <계열>` | 원문·기존·수정을 짧게 보기, 수정본의 조사 오류 검사 |
| `early_infra_2/ORCHESTRATOR_NOTE.md`, `early_infra_2/orch.py`, `early_infra_2/diff.py`, `early_infra_2/show.py` | 재점검 때 워커에게 준 공통 지시, 보정 스크립트, 수정 비교(`diff.py <모드>`), 원문과 한국어를 짧게 나란히 보기(`show.py <모드>`)의 최신 예. 계열에 맞게 고쳐 씀 |

## 8. 다른 순위로 넘긴 표기

그 계열을 검수할 때 함께 고쳐요. 보고서마다 흩어져 있던 것을 모았어요.

| 순위 | 고칠 곳 |
|---:|---|
| 12 | Refined Storage 퀘스트의 `처리 패턴` |
| 14 | Productive Bees `업그레이드 기반`→`업그레이드 베이스`(발전 과제와 퀘스트), `엔드 스톤`(바닐라 `엔드 돌`), `패트릭(Patrick) 벌`과 ATM의 `뚱이 별` |
| 24 | Aether `흑요석 각반`→`레깅스`, Eternal Starlight 블록 이름의 `벽` 50개→`담장`, Undergarden `벽` 6개 |
| 27 | PneumaticCraft `엘리베이터 기반`·`공압 문 기반`·`돌 기반`(~ Base), 주민 직업 `압력 기계`, 모드명 음역 `메카니즘` |
| 28 | Industrial Foregoing 퀘스트의 `반응기`(`basic_power`에도 있음) |
| 30 | Integrated Dynamics `크레에이티브 에너지 배터리`(오타) |
| 31 | XyCraft의 모드명 음역 `메카니즘` |
| 32 | Theurgy `아주르 실버`→`하늘빛 은`, `크림슨 아이언`→`진홍빛 철`, `촉매제`→`촉매`, `소울샌드`, `엔드 스톤`, `다크 오크` |
| 33 | Forbidden Arcanus `Quantum 주입기`, 퀘스트의 `영혼 나무 통나무`→`Soul Tree 원목`, `5등급 대장간`→`5티어 대장간`(모드 화면이 `%s티어`) |
| 36 | Cooking for Blockheads `주방 모서리` 6개의 색이 서로 바뀜(자홍색↔하늘색, 연두색↔분홍색, 회색↔회백색) |
| 37 | RFTools `기계 기반`(Machine Base), Railcraft `창의적인 기관차`, 블록 이름의 `벽` 32개→`담장` |
| 38 | SecurityCraft `슬래브` 5개→`반 블록`, `벽`→`담장`, `다크 오크`, `엔드 스톤`, `렌더링 거리`, `true로 설정` |
| 39 | Dungeons Arise `감염된 사원`(Infested Temple), Illager를 `약탈자`로 옮긴 이름, 나침반과 다른 `채굴 시설`·`불타버린 광산` |

`마을 주민`(바닐라 이름은 `주민`)은 Mahou Tsukai, Reliquary에 한 곳씩 남아 있어요.

`개체`, `재사용 대기 시간` 같은 옛 용어는 PneumaticCraft, Mahou Tsukai, Bumblezone 등 아직 검수하지 않은 모드에
많이 남아 있어요. 그 순위에서 용어집대로 바꿔요.

한국어가 아예 없는 모드의 새 번역은 재검수와 별개예요. 목록은
[추가 네임스페이스 조사](../versions/8.1/reports/additional_namespace_backlog.md)에 있어요. 플레이어 눈에 잘 띄는 것은 Just Enough Breeding(JEI 탭),
Just Zoom, Dark Mode Everywhere예요.

## 9. 원래부터 있던 오류

재검수와 무관하고 배포 검증에는 쓰이지 않아요. 새로 생긴 문제로 착각하지 않게 적어요.

- `productivebees_family.verify_languages`의 `modularbees` 키 순서 오류 1건.
- `mcw-trapdoors` JAR의 `ko_kr.json` 문법 오류. 대조 도구가 `처리하지 못함`이라고 알려 줘요.
- 7.1 시절의 `verify_common_ui.py`와 AE2 전용 옛 검증기 3개는 8.1에서 실패해요.
