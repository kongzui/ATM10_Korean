# 품질 재검수 37순위 · 기타 기술

기준 커밋 `71e14e90`의 8.1 산출물을 현재 JAR과 팩 퀘스트의 영어 원문과 다시 대조했어요. 첫 재검수이고 35~37순위를 한 번에 진행했어요.
배포 번호는 올리지 않았어요.

## 범위와 결과

| 대상 | 검토 | 수정 | 유지 |
|---|---:|---:|---:|
| `actuallyadditions` | 1,027키 | 243 | 784 |
| `railcraft` | 1,077키 | 308 | 769 |
| `stevescarts` | 709키 | 230 | 479 |
| `rftoolsbase` | 57키 | 20 | 37 |
| `rftoolsbuilder` | 97키 | 35 | 62 |
| `rftoolspower` | 65키 | 16 | 49 |
| `rftoolsstorage` | 41키 | 15 | 26 |
| `rftoolsutility` | 242키 | 53 | 189 |
| `computercraft` | 235키 | 39 | 196 |
| `advancedperipherals` | 134키 | 48 | 86 |
| `morered` | 51키 | 6 | 45 |
| `sfm` | 281키 | 32 | 249 |
| `little_big_redstone` | 293키 | 24 | 269 |
| `redstonepen` | 72키 | 12 | 60 |
| `compactmachines` | 66키 | 9 | 57 |
| `productivemetalworks` | 376키 | 23 | 353 |
| 퀘스트 `railcraft` | 117키 | 74 | 43 |
| 안내서 RFTools | 91파일 | 80 | 11 |
| 안내서 Railcraft | 42파일 | 31 | 11 |
| 안내서 Advanced Peripherals | 25파일 | 12 | 13 |
| CC: Tweaked 도움말 | 97파일 | 53 | 44 |
| SFM 예제 | 17파일 | 5 | 12 |
| Little Big Redstone 위키 | 225문장 | 8 | 217 |

Actually Additions 책 본문은 언어 키에 들어 있고, 책 소개 문구(`book.json`)는 Actually Additions와 Advanced Peripherals 두 권을 고쳤어요.
고친 문구는 오케스트레이터가 원문과 나란히 모두 읽었고, 유지한 문구는 번역투 검사와 무작위 표본으로 확인했어요. 새로 번역한 키는 없어요.
CC: Tweaked와 SFM의 명령어, 코드, 함수 이름은 번역하지 않았고, SFM 예제는 주석과 이름을 뺀 코드가 원문과 같은지 검증기로 확인했어요.

## 주요 수정 유형

- 인수인계서에 적어 둔 표기: RFTools `기계 기반`→`기계 베이스`, Railcraft `창의적인 기관차`→`크리에이티브 기관차`, 탱크 블록 이름의 `벽`→`외벽`,
  `밝은 회색`·`연한 회색`→`회백색`(Railcraft, Little Big Redstone, Ender IO, Supplementaries, Amendments, SecurityCraft).
- 오역: Railcraft `Medium Charge Wire Spool` 중전하 와이어 스풀→중형 충전 전선 타래, `Trackman` 선로맨→선로공, `Logbook` 항공 일지→방문 기록부.
- 같은 물건이 갈리던 것: `파쇄기`/`분쇄기`, `와이어`/`전선`, `채석장`(기계)/`채석기`, `포켓 차원`/`주머니 차원`, `티어`/`등급`.
- RFTools 안내서와 Railcraft 퀘스트의 기계 번역 문장. `엔티티를 사용하기 위한 것입니다`→`엔티티를 태울 때 씁니다`.
- 자리표시자 뒤 조사: Steve's Carts `[%1]가 작동하려면`→`[%1]이(가) 작동하려면`.

## 이름을 바꾼 것

| 모드 | 영어 | 기존 | 수정 | 모드 한국어 | 이유 |
|---|---|---|---|---|---|
| Railcraft | ~ Tank Wall | ~ 탱크 벽 | ~ 탱크 외벽 | - | 사용자 확정. `물탱크 외벽`과 통일 |
| Railcraft | Quarried / Abyssal Stone | 채석된 돌 / 심연의 돌 | 채석장 돌 / 심연석 | - | 짧은 재료 이름 |
| Railcraft | Coal Coke | 석탄 코크스 | 코크스 | - | 용어집, Immersive Engineering과 통일 |
| Railcraft | Sulfur ~ | 유황 ~ | 황 ~ | - | 다른 모드와 통일 |
| Railcraft | Charge Wire Spool | 충전 와이어 스풀 | 충전 전선 타래 | - | 음역 |
| RFTools | Spawner | 생성기 | 소환기 | - | 발전기 `생성기`로 읽힘 |
| RFTools | Slowness Module | 구속 모듈 | 속도 감소 모듈 | - | 바닐라 효과 이름 |
| RFTools | Shape Card (Quarry) | 형상 카드(채석장) | 형상 카드(채석기) | 모양 카드 (채석장) | 용어집 |
| CC: Tweaked | Redstone Relay | 레드스톤 중계기 | 레드스톤 릴레이 | - | 바닐라 `레드스톤 중계기`(Repeater)와 이름이 같았음 |
| Advanced Peripherals | Player Detector | 플레이어 감지 | 플레이어 감지기 | 플레이어 | 블록인데 동작 이름 |
| Actually Additions | Phantom Booster | 팬텀 부스터 | 범위 증폭기 | - | 기능이 보이게 |
| Actually Additions | Void Crystal | 보이드 수정 | 공허 수정 | - | Cataclysm과 통일 |
| Actually Additions | Drill ~ Augment | 드릴 ~ 업그레이드 | 드릴 ~ 증강 | - | 원문이 Upgrade가 아님 |
| Actually Additions | Ring Of Magnetism | 자기의 반지 | 자성의 반지 | - | `자기 자신`으로 읽힘 |
| Steve's Carts | Colorizer / Power Crystal | 컬러라이저 / 파워 크리스탈 | 색상 변경기 / 동력 수정 | - | 음역 |
| Productive Metalworks | ~ Ball | ~ 구 | ~ 볼 | - | 단위 이름. `구`는 숫자로 읽힘 |

## 판단 기록

- Railcraft의 `Tank Wall`은 담장처럼 세우는 블록이 아니라 탱크를 이루는 바깥벽이에요. 처음에는 인수인계서에 적힌 대로 `담장`으로 바꿨다가
  사용자 확인을 받아 `외벽`으로 정했어요(언어 32키, 안내서 1파일).
- `기술자의 고글`, `채굴의 렌즈`는 뜻이 통해서 유지했어요.
- Theurgy의 `Sulfur`는 용어집대로 `유황`을 유지했어요.

## 다른 모드에 맞춘 것

- `목탄`→`숯`: Mekanism 4키. `숯가루`→`숯 가루`: Potions Master. `파쇄기`→`분쇄기`: XyCraft 제작법 이름.
- 퀘스트 `building_tips`의 Railcraft 돌 이름.
- SecurityCraft와 Amendments는 색 이름 1개씩만 맞췄고 본 검수는 38순위에 해요. 범위 파일의 `name_sync_only`에 적었어요.

## 도구에서 고친 것

- `scripts/super_factory_manager_templates.py`: 후원자 명단 원문이 8.0 것이라, 예제를 다시 만들면 8.1에서 맞춘 이름이 옛 이름으로 돌아갔어요.
  원문을 현재 JAR 것으로 바꾸고 결과가 배포본과 바이트까지 같은지 확인했어요.
- `scripts/verify_quality_rereview.py`: 책 하나가 여러 JAR에 나뉜 RFTools 안내서와 `.sfml` 예제를 검사할 수 있게 했어요.

## 검증

언어·퀘스트·안내서 검증과 누적·안정판·진단 검증을 적용 전과 후에 모두 통과했어요.
35~37순위를 함께 적용해 게임에는 291파일을 썼고, 저장소와 바이트가 같아요. 게임 화면은 확인하지 않았어요.
