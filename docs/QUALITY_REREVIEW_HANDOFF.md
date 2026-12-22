# 품질 재검수 인수인계서

작성일: 2026-12-23. 마지막 작업은 27~30순위 묶음. 새 세션이 31순위부터 이어서 할 수 있게 지금 상태와 문서에 흩어져 있던
요령을 모았어요. 규칙은 `AGENTS.md`, 순서와 절차는 [재검수 계획](QUALITY_REREVIEW_PLAN.md)이 원본이고, 다르면 그쪽을 따라요.

## 1. 새 세션에서 할 말

> docs/QUALITY_REREVIEW_HANDOFF.md 읽고 31순위 소형 자동화 재검수 시작해줘. 끝나면 게임에 적용하고 바뀐 부분 예시도 보여줘.

다음 순위도 숫자와 이름만 바꿔 쓰면 돼요. 여러 순위를 한꺼번에 하고 싶으면 `31~34순위를 한꺼번에`처럼 말하면 돼요.

## 2. 지금 상태

- 단계 B(7~17순위) 검수, 1~9순위 재점검, 단계 C의 18순위 Silent Gear, 19순위 Just Dire Things, 20순위 Ars Nouveau 계열, 21순위 Iron's Spells 계열, 22순위 The Twilight Forest, 23순위 Ice and Fire, 24순위 차원·보스 6종, 25순위 Occultism, 26순위 Immersive Engineering, 27순위 PneumaticCraft, 28순위 Industrial Foregoing, 29순위 Oritech, 30순위 Integrated Dynamics 계열이 끝났고 모두 게임에 적용했어요.
- 최신 배포판은 8.1-stable.23이에요. 27~30순위는 게임에만 적용했고 배포판에는 아직 없어요. 다음 배포판(stable.24)은 사용자가 만들자고 할 때만 만들어요.
  지난 배포 뒤 바뀐 양과 이름은 `temp/rereview/rel_stats.py <지난 배포 커밋>`으로 셀 수 있어요.
- 31순위부터는 시작하지 않았어요. 범위 파일도 만들지 않았어요.
- stable.23은 [번역 누락 보충](../versions/8.1/reports/missing_translation.md)을 담은 배포예요.
  번역 원본은 `working/missing_translation/`, 도구는 `scripts/missing_languages.py`와 `scripts/missing_guides.py`예요.
  이 모드들의 값을 고칠 때는 산출물과 번역 원본을 함께 고쳐요. 안내서는 검증기가 둘이 같은지 봐요.
- 사용자가 게임 화면에서 확인할 곳: 인벤토리 왼쪽 위 톱니바퀴(FTB Library), 탐험가의 나침반 구조물 이름, Mekanism Ponder 화면,
  Sophisticated Storage 장식 테이블의 부위 이름, Tempad 지식 투사기 설명, Lootr 발전 과제,
  Pipez 반전 필터의 `제외:`, XNet의 `중지 조건` 설명, 텔레포트 패드 이동 대상의 `더 비욘드`,
  Silent Gear 장비 툴팁과 특성 설명, Just Dire Things 안내서의 시간 지팡이 페이지(깨져 있던 `#text`를 고침),
  Ars Nouveau 마도서의 문양 설명, 낡은 공책, 방어구 세트와 포탑 이름, Iron's Spells 주문 설명과 사망 메시지,
  The Twilight Forest의 발전 과제와 도움말, 탐험 수첩,
  Ice and Fire의 드래곤 정보 화면과 지휘봉 메시지, 현수막 이름, 퀘스트 챕터,
  Occultism의 정령 사전(책 본문의 줄바꿈과 아이템 이름), 의식 메시지, 이계나무 가구 이름,
  차원·보스 6종의 발전 과제와 퀘스트 챕터, The Bumblezone 여왕의 거래 메시지, Eternal Starlight의 비자나무 가구 이름,
  Immersive Engineering의 공학자의 설명서(줄바꿈과 링크), 퀘스트 챕터, HV·MV·LV 연결기와 카트리지 이름,
  PneumaticCraft 프로그래머의 퍼즐 조각 이름과 툴팁 길이, 안내서, Industrial Foregoing 인피니티 도구 등급,
  Oritech 안내서 목차와 정보 상자, 증강 이름, Integrated Dynamics 논리 프로그래머의 연산자 이름과 멘릴나무 가구.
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
  `저편`(The Other Place), `풀려난 ~`(Unbound), 한국어로 바꾼 마법진 이름(`아비아르의 원` 등),
  차원·보스 6종의 `비자나무`(예전 `개비자나무`), `샘석`·`온천석`(Springstone), `별불꽃`, `심층 은`, `달고리`, `부서진 검`, `뒤엉킨 자`,
  `흑강 원형 방패`, `해일 발톱`, `고기 분쇄기`, `불사르는 자`,
  Immersive Engineering의 `HV·MV·LV 전선 연결기`(예전 `고압 ~`), `아이템 일괄 처리기`, `계기용 변류기`, `빈 산탄 탄피`, `추가 드릴 날`,
  `공학자의 ~`(원래 `엔지니어의 ~`), `아크로`(원래 `아크 화로`), `원예용 온실`(원래 `원예기`), `병입기`(원래 `병조림기`).
  PneumaticCraft의 `공기통 묶음`(Air Canister Array), `송풍구 튜브 모듈`(Air Grate), `에칭액`, `몬스터 생성기 자극기`(Agitator), 퍼즐 조각 `이동`(Jump)·`대기 모드`(Standby),
  Industrial Foregoing의 `알뜰한 화로`(Resourceful Furnace), `인피니티 배낭·망치·핵폭탄`, 도구 등급 `조악`·`영웅`,
  Oritech의 `기계 코어`(예전 `기계 핵`), `수상한 용기`, `주조기`, `송전 전봇대`, `급속 애드온`(Burst), `얌전한 핵폭발`(Boring Nukes), 증강 `순보`·`광석 투시`·`사이오닉 일격`,
  Integrated Dynamics의 `멘릴나무`, `농축된 멘릴나무 원목`, `월드 판독기`.
  답이 오면 되돌리거나 유지해요.

## 3. 다음 할 일

| 차례 | 계열 | 분량 | 참고 |
|---:|---|---|---|
| 1 | 31순위 소형 자동화 | 재검수 계획 3장 | 8장의 31순위 줄도 함께. 아래 4장 |
| 2 | 단계 D의 나머지(32순위부터) | 재검수 계획 3장 | Mahou Tsukai는 기계 번역투가 심해 먼저 해도 좋음 |

한 번에 한 계열만 하고 보고한 뒤 멈춰요. 사용자가 계열마다 결과를 보고 고칠 곳을 정해요.
사용자가 여러 순위를 한꺼번에 하자고 하면 멈추지 않고 이어서 해요. 27~30순위가 그 예예요.

## 4. 다음 계열을 시작할 때 알아 둘 것

- 재점검이 아니라 **첫 재검수**예요. 범위 파일과 대조 자료부터 만들어요. 기준 커밋은 시작할 때의 HEAD로 적어요.
- 병합 스크립트는 `temp/rereview/occ_orch.py`(이름 대응표 + 워커 분할본 + 보정)를 본떠요. 보정은 `occ_fix.py`처럼 바꿀 곳과 바꿀 말을
  적은 스크립트로 만들면 다시 돌릴 수 있어요.
- 이름을 먼저 대응표로 정해 스크립트로 바꾸고 문장만 워커에게 맡기면 표기가 거의 섞이지 않아요. 같은 영어가 여러 곳에 나오면 한 워커에게 묶어요.
- 범위 파일의 `status`가 `completed`가 아니면 안정판 검증이 `기준 output과 검증 해시가 달라요`로 멈춰요. 반영한 뒤 바꾸고 돌려요.
- 퀘스트는 숫자까지 원문과 같아야 해요. 원문에 숫자가 없으면 `1층` 대신 `첫째 층`처럼 써요.
- 숨김 라이선스 퀘스트는 문단을 원문과 같은 수로 나눠야 해요. 원문이 5문단이면 스크립트의 한 문단짜리 문구가 검사에 걸려요.
- 이름을 바꾸면 BiblioWoods 가구, Hostile Neural Networks 설명, 다른 퀘스트 챕터도 찾아봐요. `temp/rereview/dim_link.py`가 그 예예요.
- `포트`와 `연결부`, `보관함`과 `인벤토리` 같은 일반 낱말도 이름 대응표에 넣어요. 26순위에서 워커마다 다르게 써서 마지막에 맞췄어요.
- 이름을 스크립트로 바꾸면 조사가 어긋날 수 있어요. 합친 뒤 `josa.py`를 돌려요.
- 안내서를 크게 다시 쓰면 기준 한국어와 태그 순서가 달라져요. 범위 파일의 `guide_roots`에 `"jar": "<모드>-*.jar"`를 적으면 검증기가 기준 대신
  JAR의 영어 원문과 비교해요(`.json`, `.mdx`). 27~29순위의 `scope.json`이 그 예예요.
- 다른 모드에 함께 쓰인 이름을 고칠 때는 그 모드를 이번 범위 파일의 `language_namespaces`나 `quest_files`에 더하고, 예전 계열 수정본의 같은 키도 새 값으로 맞춰요.
- 여러 순위를 함께 하면 워커 30개 안팎까지 동시에 돌려도 표기가 거의 섞이지 않았어요. 이름 대응표를 먼저 산출물 초안에 적용해 둔 덕분이에요.
- 설명서가 `.txt`나 `.md` 파일이면 숫자를 기준 한국어와 비교해요. 원문대로 고쳐 숫자가 달라진 파일은 범위 파일의
  `guide_number_exceptions`에 숫자와 이유를 적어요. 26순위의 `scope.json`이 그 예예요.
- `basic_armor` 챕터의 방어구 제목은 모두 `~ 갑옷`이고 모드별 챕터는 `~ 방어구`예요. 바꾸려면 챕터 전체를 한 번에 바꿔야 해요.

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
| `ie_pre.py`, `ie_pre2.py`, `ie_orch.py`, `ie_fix.py`, `ie_show.py`, `ie_put.py` | 26순위의 이름 선적용, 대조 자료, 병합, 보정, 검토용 출력, 설명서 쓰기. 설명서가 있는 계열의 최신 예 |
| `c4/` | 27~30순위 도구. 이름표(`names.py`), 선적용과 대조 자료(`pre.py`), 워커 결과 검사(`check.py`), 비교(`show.py`), 병합(`merge.py`), 보정(`fix.py`), 이름 대조(`namecheck.py`, `idname.py`), 남은 옛 이름 찾기(`sync.py`), 번역투 찾기(`sig.py`). 여러 계열을 함께 할 때의 최신 예 |
| `apply_batch.py <이름> [dry]` | 경로가 많을 때 나눠서 적용하고 바이트 비교. 뒤에 `refresh_route_audits.py temp/rereview/apply_<이름>.json`을 돌림 |
| `early_infra_2/ORCHESTRATOR_NOTE.md`, `early_infra_2/orch.py`, `early_infra_2/diff.py`, `early_infra_2/show.py` | 재점검 때 워커에게 준 공통 지시, 보정 스크립트, 수정 비교(`diff.py <모드>`), 원문과 한국어를 짧게 나란히 보기(`show.py <모드>`)의 최신 예. 계열에 맞게 고쳐 씀 |

## 8. 다른 순위로 넘긴 표기

그 계열을 검수할 때 함께 고쳐요. 보고서마다 흩어져 있던 것을 모았어요.

| 순위 | 고칠 곳 |
|---:|---|
| 12 | Refined Storage 퀘스트의 `처리 패턴` |
| 14 | Productive Bees `업그레이드 기반`→`업그레이드 베이스`(발전 과제와 퀘스트), `엔드 스톤`(바닐라 `엔드 돌`), `패트릭(Patrick) 벌`과 ATM의 `뚱이 별` |
| 31 | XyCraft의 모드명 음역 `메카니즘` |
| 32 | Theurgy `아주르 실버`→`하늘빛 은`, `크림슨 아이언`→`진홍빛 철`, `촉매제`→`촉매`, `소울샌드`, `엔드 스톤`, `다크 오크` |
| 33 | Forbidden Arcanus `Quantum 주입기`, 퀘스트의 `영혼 나무 통나무`→`Soul Tree 원목`, `5등급 대장간`→`5티어 대장간`(모드 화면이 `%s티어`) |
| 36 | Cooking for Blockheads `흰색 주방 모서리`→`하얀색` |
| 37 | RFTools `기계 기반`(Machine Base), Railcraft `창의적인 기관차`, 블록 이름의 `벽` 32개→`담장`, `밝은 회색`→`회백색` 8개(Little Big Redstone 4, Ender IO `연한 회색` 6 등 다른 모드에도 있음) |
| 38 | SecurityCraft `슬래브` 5개→`반 블록`, `벽`→`담장`, `다크 오크`, `엔드 스톤`, `렌더링 거리`, `true로 설정` |
| 39 | Dungeons Arise `감염된 사원`(Infested Temple), Illager를 `약탈자`로 옮긴 이름, 나침반과 다른 `채굴 시설`·`불타버린 광산` |

`마을 주민`(바닐라 이름은 `주민`)은 Mahou Tsukai, Reliquary에 한 곳씩 남아 있어요.

`개체`, `재사용 대기 시간` 같은 옛 용어는 Mahou Tsukai 등 아직 검수하지 않은 모드에
많이 남아 있어요. 그 순위에서 용어집대로 바꿔요.

한국어가 아예 없던 모드는 모두 번역했어요. 일부러 남긴 영어와 이유는
[번역 누락 보충 보고서](../versions/8.1/reports/missing_translation.md) 3장에 있어요.

## 9. 원래부터 있던 오류

재검수와 무관하고 배포 검증에는 쓰이지 않아요. 새로 생긴 문제로 착각하지 않게 적어요.

- `productivebees_family.verify_languages`의 `modularbees` 키 순서 오류 1건.
- `mcw-trapdoors` JAR의 `ko_kr.json` 문법 오류. 대조 도구가 `처리하지 못함`이라고 알려 줘요.
- 7.1 시절의 `verify_common_ui.py`와 AE2 전용 옛 검증기 3개는 8.1에서 실패해요.
