# 품질 재검수 2순위 재점검 · 항상 보는 공통 UI

8.1-stable.9와 stable.11에서 두 번에 나눠 끝낸 2순위 전체를 기준 커밋 `ec70c1dd`의 산출물로 다시 검수했어요. "모드에 원래
있던 한국어도 같은 기준으로 심사한다"는 기준과 그 뒤에 바뀐 이름을 적용했고 배포 번호는 올리지 않았어요. 지난 기록은
[1부 보고](quality_rereview_common_ui.md)와 [2부 보고](quality_rereview_common_ui_2.md)에 있어요.

Sonnet 워커 4개가 13개 모드를 나눠 읽었어요. 오케스트레이터는 워커가 고친 키를 모두 확인하고, 유지한 키는 모드별 표본과
번역투 검사로 봤어요. Explorer's Compass의 구조물 이름은 전체 목록을 직접 훑었고, FTB Library를 새로 번역했어요.

## 범위와 결과

| 네임스페이스 | 검토 | 수정 | 유지 | 새 번역 |
|---|---:|---:|---:|---:|
| `jei` | 312 | 13 | 299 | 0 |
| `jade` | 410 | 32 (숨은 검색어 18) | 378 | 0 |
| `ftbquests` | 768 | 47 | 721 | 0 |
| `ftbchunks` | 346 | 38 | 308 | 0 |
| `ftbteams` | 113 | 17 | 96 | 0 |
| `ftbultimine` | 89 | 4 | 85 | 0 |
| `ftbessentials` | 94 | 10 | 84 | 0 |
| `ftbfiltersystem` | 65 | 5 | 60 | 0 |
| `journeymap` | 1,402 | 106 | 1,296 | 0 |
| `curios` | 76 | 1 | 75 | 0 |
| `waystones` | 356 | 11 | 345 | 0 |
| `naturescompass` | 44 | 0 | 44 | 0 |
| `explorerscompass` | 766 | 7 | 759 | 22 |
| `ftblibrary` (새로 추가) | 0 | 0 | 0 | 113 |
| 합계 | 4,841 | 291 | 4,550 | 135 |

`twilightforest` 2키, `repurposed_structures` 1키, `ars_nouveau` 1키는 이름만 맞췄고 전체 검수는 각자의 순위에서 해요
(범위 파일의 `name_sync_only`). 퀘스트·KubeJS 변경은 없어요.

수정본은 `working/quality_rereview/common_ui_recheck/`에 있어요. 지난 수정본과 겹치는 23키는 `common_ui`·`common_ui_2`도 새 값으로
맞췄어요.

## 인벤토리 왼쪽 위 톱니바퀴(FTB Library)

- 사용자 제보예요. 톱니바퀴 버튼과 그 설정 화면은 `FTB Library`가 그리는데, 모드에 한국어가 없고 프로젝트에도 빠져 있어
  113개 문구가 모두 영어였어요. 버튼 이름·설명, 클라이언트 설정, 색상 선택기, 아이템·유체·이미지 선택 화면을 번역했어요.
- 같은 줄의 다른 버튼(퀘스트, 내 팀, 지도, 청크 소유 관리자, 휴지통, FTB Ultimine 설정)은 이미 한국어예요.

## 영어로 보이던 구조물 이름

설치된 모드의 구조물 889개를 나침반의 한국어 키와 대조했더니 22개가 비어 있어 `Ancient City`처럼 나왔어요. 바닐라 3개
(`고대 도시`, `시련의 회당`, `흔적 폐허`), Ad Astra 8개, The Aether 6개, Moog's Voyager Structures 5개를 채웠어요.

## 주요 수정 유형

- 뜻이 뒤바뀐 문구: FTB Chunks의 웨이포인트 공유 채팅(`공유받았습니다`→`공유했습니다`), JourneyMap의 HUD 그리기 순서
  (`상태 효과 뒤`→`상태 효과 다음`), 알림의 `From`(`에서`→`보낸 사람`), FTB Quests의 `Loot Size`(`전리품 크기`→`전리품 개수`).
- 뜻이 안 통하던 이름: `플레이어 요`·`플레이어 피치`→`플레이어 시선 좌우각`·`상하각`, `빈 가중치`→`보상 없음 가중치`,
  `주변 생물`(Ambient)→`환경 생물`, `내 진행 방향`(My Heading)→`내가 보는 방향`.
- 모드 내장 한국어: 화면 구석 위치 `좌측 상단`→`왼쪽 위`, Jade의 `벌집`(Beehive)→`벌통`, 악기 이름에 붙은 설명 제거,
  JEI 나무 문 설명, `생일 축하합니다 %1$s!`의 어순.
- 화면과 다르던 이름: 설명 속 `모두 받기`→`모든 보상 받기` 버튼, `NEVER`·`ALWAYS` 같은 선택값→화면에 나오는 `안 함`·`항상`,
  `disable_protection`→`소유 지역 보호 비활성화`.
- 문장 틀: `true이면/false이면`→`켜면/끄면`, `해당`, 명령 결과의 명사형, 사람 이름 뒤 `%s 님`, Reset은 `초기화`.
- Jade 설정 검색창에서 한국어로도 찾을 수 있게 숨은 검색어 18개에 한국어 낱말을 덧붙였어요.

## 판단 기록

- FTB Quests 퀘스트 편집 화면의 `add_line`과 `add_image`는 모드 영어가 서로 바뀌어 있어, 실제 동작대로
  `텍스트 줄 삽입`과 `이미지 삽입`으로 적었어요.
- 같은 키가 두 모드 파일에 다르게 적혀 있으면 어느 쪽이 보일지 알 수 없어요. `리치 탑`, `나가 안뜰`, `요새 (네더)`, `주문 포커스`로
  맞췄어요. `네더 요새`는 바닐라 Nether Fortress의 이름이라 쓰지 않았어요.
- Dungeons Arise의 Infested Temple은 거미줄과 동굴 거미가 있는 곳이라 `벌레 먹은`(나무가 썩은) 대신 `벌레 들끓는 사원`으로 적었어요.
- `mvs.sunzi_gate`(`Sunzi 문`)는 이름의 뜻을 확인하지 못해 유지했어요.

## 도구 변경

- `scripts/quality_rereview_lang.py`와 `scripts/verify_quality_rereview.py`가 한국어 파일이 아예 없던 모드도 받아요. 범위 파일의
  `new_language_namespaces`에 적은 모드만 허용하고, 모든 키를 `added_english.json`의 영어 원문으로 검사해요.

## 검증과 적용

- 언어 반영 도구 오류 0, `verify_quality_rereview.py`, `verify_stable_release.py --version 8.1 --no-write`, `ruff` 통과.
- 게임이 꺼진 상태에서 언어 16파일을 선택 적용했어요(새 파일 `ftblibrary` 포함). 계획 밖 변경은 없고 저장소와 게임 파일이 같아요.
  원래 파일은 `temp/backups/20261222_134208_054136/`에 있어요.
- 게임 화면은 직접 보지 못했어요. 톱니바퀴 버튼과 나침반 목록은 화면 확인이 필요해요.

## 다른 계열로 넘긴 항목

- Dungeons Arise: 탐험 지도와 발전 과제의 `감염된 사원`(Infested Temple), Illager를 `약탈자`로 옮긴 이름, 나침반과 다른
  `채굴 시설`·`불타버린 광산`.
- Repurposed Structures의 지도 이름 `네더 요새 지도`가 어느 구조물인지 확인 필요.
- 한국어 파일이 없는 화면·편의 모드: Just Enough Breeding(JEI 탭), Just Zoom, Dark Mode Everywhere, Not Enough Animations,
  Bridging Mod, Storage Delight 등. 목록은 [추가 네임스페이스 조사](additional_namespace_backlog.md)에 있어요.
