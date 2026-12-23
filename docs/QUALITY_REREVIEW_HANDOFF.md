# 품질 재검수 인수인계서

작성일: 2026-12-23. 마지막 작업은 41-4(Chipped·Chisel·Rechiseled)이고, 이것으로 1~41순위를 모두 한 번씩 마쳤어요. 지금 상태와 문서에 흩어져 있던
요령을 모았어요. 규칙은 `AGENTS.md`, 순서와 절차는 [재검수 계획](QUALITY_REREVIEW_PLAN.md)이 원본이고, 다르면 그쪽을 따라요.

## 1. 새 세션에서 할 말

> docs/QUALITY_REREVIEW_HANDOFF.md 읽고 stable.26 배포판 만들어줘.

순위가 있는 재검수는 남지 않았어요. 다음 배포판을 만들지는 사용자가 정해요.

## 2. 지금 상태

- 단계 B(7~17순위) 검수, 1~9순위 재점검, 단계 C의 18순위 Silent Gear, 19순위 Just Dire Things, 20순위 Ars Nouveau 계열, 21순위 Iron's Spells 계열, 22순위 The Twilight Forest, 23순위 Ice and Fire, 24순위 차원·보스 6종, 25순위 Occultism, 26순위 Immersive Engineering, 27순위 PneumaticCraft, 28순위 Industrial Foregoing, 29순위 Oritech, 30순위 Integrated Dynamics 계열, 단계 D의 31순위 소형 자동화, 32순위 Theurgy·Mahou Tsukai, 33순위 기타 마법, 34순위 8.1 신규 콘텐츠, 35순위 MineColonies 계열, 36순위 음식·농업, 37순위 기타 기술, 38순위 SecurityCraft·Supplementaries, 39순위 생물 군계·구조물·몹, 단계 E의 40순위 클라이언트 설정 UI가 끝났고 모두 게임에 적용했어요.
- 최신 배포판은 8.1-stable.25예요. 40순위까지 고친 내용이 모두 들어 있어요. 41-1~41-4에서 고친 5,873키는 게임에만 적용했고 배포판에는 아직 없어요. 다음 배포판(stable.26)은 사용자가 만들자고 할 때만 만들어요.
  지난 배포 뒤 바뀐 양과 이름은 `temp/rereview/rel_stats.py <지난 배포 커밋>`으로 셀 수 있어요.
- 41-1([보고](../versions/8.1/reports/quality_rereview_building_biblio.md)), 41-2([보고](../versions/8.1/reports/quality_rereview_building_furniture.md)), 41-3([보고](../versions/8.1/reports/quality_rereview_building_macaws.md)), 41-4([보고](../versions/8.1/reports/quality_rereview_building_chisel.md))가 모두 끝났어요.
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
  Oritech 안내서 목차와 정보 상자, 증강 이름, Integrated Dynamics 논리 프로그래머의 연산자 이름과 멘릴나무 가구,
  Mahou Tsukai의 책과 설정 화면, 왼쪽 위 `마력` 막대, Theurgy 책과 연금술 유황 이름, Modular Routers의 모듈 이름, LaserIO 설정 값(`켜짐`/`꺼짐`),
  EvilCraft 책, Nature's Aura 책 제목, Neo Vitae 책(등급 표기와 `Vitaemancy`), Logistics Networks 안내서,
  MineColonies의 주민 대사와 연구 화면, 건물 설정 화면, Railcraft의 탱크·돌 이름과 퀘스트 챕터, Actually Additions 책, RFTools 안내서,
  CC: Tweaked의 `help` 명령 화면, SFM 예제 목록, Pam's HarvestCraft 2의 음식 이름,
  SecurityCraft 설명서와 블록 설정 화면, Supplementaries 설정 화면과 스피커 블록, 우민 구조물 이름, Living Things 안내서,
  비디오 설정의 Sodium Extra 항목, Iris 셰이더 팩 화면, FancyMenu 편집기의 긴 메뉴 이름,
  BiblioCraft의 시계 설정 화면과 타자기, FramedBlocks 툴팁과 프레임 절단기 화면, 구리 광산 수레와 구리 도구 이름,
  Macaw's 문 도안과 창턱, 축제 장식의 가랜드 이름,
  Chipped 작업대 화면과 무늬 블록 이름, Rechiseled 끌 화면의 `모든 모양에 적용` 문구.
- 사용자에게 의견을 물어 둔 이름은 [되돌릴 만한 이름](REVERT_CANDIDATES.md)에 원문, 기존 이름과 함께 모아 두었어요. 답이 오면 되돌리거나 유지하고 그 줄을 지워요.

## 3. 다음 할 일

| 차례 | 계열 | 분량 | 참고 |
|---:|---|---|---|
| 1 | 배포판 stable.26 | 41순위 전체 | 사용자가 만들자고 할 때만. 41순위에서 이름이 바뀐 블록이 많으니 이름 변경표는 무늬 단위로 묶어요 |

41순위는 31개 모드 45,467키라 네 묶음으로 나눠서 했어요. 큰 계열을 다시 볼 때 참고하도록 방법을 남겨요.
사용자가 "일반적으로 재검수하던 대로" 하라고 정했어요. 이름이 규칙적이어도 낱말표나 프로그램 대조로 대신하지 말고,
워커가 전체 문구를 영어 원문과 나란히 읽고 오케스트레이터가 고친 키를 모두 확인해요.
41-1 도구는 `temp/rereview/c9/`에 있어요. `pairs.py`(대조 파일: 같은 영어는 한 번만, 재료별로 묶어 `영어 | 한국어` 한 줄씩),
`NOTE.md`(워커 공통 지시), `check.py`(워커 결과 검사), `cover.py <세션 폴더의 subagents>`(워커가 실제로 읽은 줄 수), `merge.py`와 `fix.py`(합치기와 보정)예요.
한 줄 형식이면 워커 하나가 2,200~3,200줄(약 160~235KB)을 1분 안에 읽었고 토큰은 16만~23만이었어요.
41-2 도구는 `temp/rereview/c10/`에 있고 41-3에는 이쪽을 복사해 쓰는 편이 좋아요. 용어를 먼저 맞추는 `core.py`의 `PRE`, 화면 문구는 키까지 보여 주는
`pairs.py`가 더해졌어요. 워커를 부르기 전에 `temp/rereview/c9/vanfast.py`로 바닐라 이름과 다른 곳을 먼저 찾으면 큰 묶음이 바로 드러나요(모드 목록은 `temp/rereview/dec.py`).
워커는 규칙적인 이름을 거의 고치지 않으니, 형태 이름과 문장은 오케스트레이터가 한 번 더 읽어요.
41-3 도구는 `temp/rereview/c11/`에 있고 41-4에는 이쪽을 복사해 써요. `temp/rereview/c10/forms.py`는 색·나무·돌을 뺀 형태 이름표를 뽑고(모드 목록은 `dec.py`),
`c11/look.py`는 JAR의 그림을 한 장(`sheet.png`)에 모아 보여 줘요. 무늬 이름은 이름만 보고 정하지 말고 그림을 같이 봐요.
41-4 도구는 `temp/rereview/c12/`에 있어요. `core.py`가 무늬마다 한국어 틀(`TPL`)을 두고 재료를 끼워 넣고, `sheet.py`가 Chipped 그림을 모아 보여 줘요.
`scripts/chipped_family.py`와 `working/chipped/`의 낱말표는 처음 번역 때의 것이라 다시 돌리면 옛 이름으로 되돌아가요.

| 묶음 | 모드 | 키 | 볼 것 |
|---|---|---:|---|
| 41-1 (완료) | `bibliocraft`, `bibliowoods`, `bibliobiomes` | 22,431 | 488키 수정. 이름은 대부분 이미 맞았음 |
| 41-2 (완료) | 가구·색 블록·조명·유리 13개 | 5,642 | 553키 수정. 구리 산화 단계, 압력판, 레일 같은 바닐라 이름이 많았음 |
| 41-3 (완료) | Macaw's 11개(`mcw~`) | 3,456 | 417키 수정. 그림과 모형을 보고 `창턱`, `막힌줄눈`처럼 뜻이 틀린 이름을 고침 |
| 41-4 (완료) | `chipped`, `chisel`, `rechiseled`, `rechiseledcreate` | 13,938 | 4,407키 수정. 무늬 이름을 그림으로 확인해 뜻이 틀린 것, 바닐라와 다른 것, 어순을 고침 |

한 번에 한 계열만 하고 보고한 뒤 멈춰요. 사용자가 계열마다 결과를 보고 고칠 곳을 정해요.
사용자가 여러 순위를 한꺼번에 하자고 하면 멈추지 않고 이어서 해요. 27~30순위, 31~34순위, 35~37순위, 38~39순위가 그 예예요.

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
- Neo Vitae, Auroral, Ad Astra, Logistics Networks의 문구를 고치면 `working/<모드>/`의 검수 기록(`review.json`, `quest_audit.json`,
  `guide/review.json`)도 새 번역으로 맞춰야 안정판 검증을 통과해요. `temp/rereview/c6/evid.py`가 한 번에 맞춰요. Neo Vitae 책은 원문이 숫자를
  낱말로 쓴 문장에 아라비아 숫자를 쓸 수 없어요(`열 초`). `chkv.py`로 몇 초 만에 미리 볼 수 있어요.
- 고친 값이 다시 기준값과 같아지면 수정본에서 빠져 산출물에 옛 수정이 남아요. `temp/rereview/c5/back.py`가 되돌려요.
- 범위에 없는 모드의 이름을 한두 개 맞추면 안정판 검증이 `범위 밖 변경`으로 멈춰요. 그 모드를 범위 파일의 `language_namespaces`,
  `language_sources`, `name_sync_only`에 더하고 `lang/<모드>.json`에 바꾼 키만 적어요. 37순위의 `scope.json`이 그 예예요.
- 책 하나를 여러 JAR이 나눠 담으면 `guide_roots`의 `jar`를 목록으로 적어요(37순위 RFTools).
- SFM 예제는 `scripts/super_factory_manager_templates.py`의 번역표를 고치고 `normalize`, `build`로 만들어요. 산출물만 고치면 다음 `build`가 되돌려요.
- 산출물에 반영한 뒤 병합을 다시 돌릴 때는 이름 도구가 반영된 산출물이 아니라 기준 커밋 값을 읽어야 해요.
  `c6/names.py`는 `c6/base_lang/`의 사본을 읽어요. 그렇지 않으면 이름 수정이 빠지거나 두 번 들어가요.
- `basic_armor` 챕터의 방어구 제목은 모두 `~ 갑옷`이고 모드별 챕터는 `~ 방어구`예요. 바꾸려면 챕터 전체를 한 번에 바꿔야 해요.

## 5. 사용자가 정한 기준

`AGENTS.md`와 용어집에 모두 들어 있어요. 특히 자주 걸리는 것만 적어요.

- 모드에 원래 있던 한국어도 봐주지 않고 심사해요. 틀림, 안 통함, 어색함, 겹침이면 고치고, 품질이 비슷하면 원래 이름을 둬요
  (`폭발내성`, `깎여나간`).
- 설명·조건·수치는 `~니다/~하세요`, 농담·혼잣말·말 걸기만 `~요`예요. 원문이 농담이면 재치 있게 푼 기존 표현을 유지해요.
- 사용자가 직접 정한 이름은 되돌리지 않아요: `녹은 ~`(Molten, `노심 용융`만 예외), `석류석`(Garnet), `활기찬`(Vibrant), `반응로`(Draconic), `마나` 셀, `수맥봉`, `허용 목록/차단 목록`,
  `저장소 링크`(Storage Link)와 `저장소 커넥터`(Storage Connector), `업그레이드: 생산성 알파` 형식, Railcraft `탱크 외벽`(Tank Wall), BaBee와 나무 품종 원문, 벌 이름의 영어 병기, `마법 부여 베이스`.
- 사용자가 "답변만"이라고 하면 파일을 바꾸지 않아요. 추천안을 말하고 고치라는 말을 기다려요.
- 완료 보고 끝에는 되돌릴 만한 변경만 `원문 / 기존 / 수정 / 바꾼 이유` 표 하나로 보여 줘요. 잘된 번역 예시나 원문 없는 이름 목록은 싣지 않아요. 쉬운 말로 짧게 써요.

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
| `c4/` | 27~30순위 도구. 이름표(`names.py`), 선적용과 대조 자료(`pre.py`), 워커 결과 검사(`check.py`), 비교(`show.py`), 병합(`merge.py`), 보정(`fix.py`), 이름 대조(`namecheck.py`, `idname.py`), 남은 옛 이름 찾기(`sync.py`), 번역투 찾기(`sig.py`) |
| `c5/` | 31~34순위 도구. `c4/`를 고친 것으로 여러 계열을 함께 할 때의 최신 예. 계열 구성은 `cfg.py`에만 적음. 반영(`put.py`), 계열 밖 이름 맞춤(`ext.py`), 검수 기록 갱신(`evid.py`), 엄격 검사(`chkv.py`), md 안내서 비교(`mdview.py`)를 더함. `NOTE.md`에 워커 공통 지시 |
| `c6/` | 35~37순위 도구. `c5/`를 고친 것으. 유지 문구 보기(`kept.py`), 병합 상태 찾기(`mm.py`), 같은 영어 이름의 다른 표기 찾기(`xname.py dup`, `xname.py col`), 상태와 산출물 비교(`statecmp.py`)를 더함. `ext.py`의 치환 목록과 `split.py`의 분류는 계열마다 바꿔 씀 |
| `c7/` | 38~39순위 도구. `c6/`을 고친 것으로 이름이 많은 계열의 최신 예. 바닐라 1.21.1 한국어 찾기(`van.py`), 이름 규칙 조합과 파생형 검사(`names.py`, `forms.py`), 계열 밖 옛 이름 찾기와 맞춤(`outer.py`, `outer2.py`, `outsync.py`), 반영(`put7.py`)을 씀. 기준 커밋 언어 사본은 `base_lang/` |
| `c8/` | 40순위 도구. `c7/`을 고친 것으로 문장이 많은 계열의 최신 예. 같은 영어 묶기(`pre.py`의 `dup.json`), 고친 문구 나란히 보기(`rvw.py`), 병합 상태 검색(`gx.py`), 같은 영어 다른 번역과 인용 이름 불일치 찾기(`cons.py`)를 더함 |
| `apply_batch.py <이름> [dry]` | 경로가 많을 때 나눠서 적용하고 바이트 비교. 뒤에 `refresh_route_audits.py temp/rereview/apply_<이름>.json`을 돌림 |
| `early_infra_2/ORCHESTRATOR_NOTE.md`, `early_infra_2/orch.py`, `early_infra_2/diff.py`, `early_infra_2/show.py` | 재점검 때 워커에게 준 공통 지시, 보정 스크립트, 수정 비교(`diff.py <모드>`), 원문과 한국어를 짧게 나란히 보기(`show.py <모드>`)의 최신 예. 계열에 맞게 고쳐 씀 |

## 8. 다른 순위로 넘긴 표기

그 계열을 검수할 때 함께 고쳐요. 보고서마다 흩어져 있던 것을 모았어요.

| 순위 | 고칠 곳 |
|---:|---|
| 12 | Refined Storage 퀘스트의 `처리 패턴` |
| 14 | Productive Bees `업그레이드 기반`→`업그레이드 베이스`(발전 과제와 퀘스트), `엔드 스톤`(바닐라 `엔드 돌`), `패트릭(Patrick) 벌`과 ATM의 `뚱이 별` |
| - | 이미 끝난 계열에 남은 색 이름 `흰색`→`하얀색`: Immersive Engineering 31, AE2 8, Corail Tombstone 4, Waystones 1, Productive Bees 1. 다음에 그 모드를 고칠 때 함께 |

`개체`, `재사용 대기 시간` 같은 옛 용어는 아직 검수하지 않은 모드에
많이 남아 있어요. 그 순위에서 용어집대로 바꿔요.

한국어가 아예 없던 모드는 모두 번역했어요. 일부러 남긴 영어와 이유는
[번역 누락 보충 보고서](../versions/8.1/reports/missing_translation.md) 3장에 있어요.

## 9. 원래부터 있던 오류

재검수와 무관하고 배포 검증에는 쓰이지 않아요. 새로 생긴 문제로 착각하지 않게 적어요.

- `productivebees_family.verify_languages`의 `modularbees` 키 순서 오류 1건.
- `mcw-trapdoors` JAR의 `ko_kr.json` 문법 오류. 대조 도구가 `처리하지 못함`이라고 알려 줘요.
- 7.1 시절의 `verify_common_ui.py`와 AE2 전용 옛 검증기 3개는 8.1에서 실패해요.
