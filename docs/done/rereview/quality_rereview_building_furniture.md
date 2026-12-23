# 품질 재검수 41-2 · 가구·색 블록·조명·유리

기준 커밋 `f97a2930`의 8.1 산출물을 현재 JAR의 영어 원문과 다시 대조했어요. 첫 재검수예요. 배포 번호는 올리지 않았어요.
41순위 건축·장식 대량 변형의 둘째 묶음이에요.

## 범위와 결과

| 대상 | 검토 | 수정 | 유지 |
|---|---:|---:|---:|
| `everythingcopper` | 356키 | 185 | 171 |
| `dyenamicsandfriends` | 2,090키 | 183 | 1,907 |
| `additional_lights` | 157키 | 71 | 86 |
| `framedblocks` | 436키 | 34 | 402 |
| `luminax` | 193키 | 32 | 161 |
| `dyenamics` | 253키 | 31 | 222 |
| `refurbished_furniture` | 654키 | 16 | 638 |
| `glassential` | 151키 | 1 | 150 |
| `xtonesreworked` | 547키 | 0 | 547 |
| `handcrafted` | 392키 | 0 | 392 |
| `simplylight` | 192키 | 0 | 192 |
| `connectedglass` | 120키 | 0 | 120 |
| `factory_blocks` | 101키 | 0 | 101 |
| 합계 | 5,642키 | 553 | 5,089 |

이름을 맞추려고 `create` 2키와 `create_dragons_plus` 5키도 고쳤어요. 새로 번역한 키는 없어요.
건축 팁 퀘스트 챕터에 나오는 이 모드들의 이름은 이미 맞아서 고치지 않았어요.

## 진행 방법

바닐라 이름과 다른 곳을 먼저 프로그램으로 찾아 용어를 맞춘 뒤, 같은 영어를 한 번만 실은 5,466줄을 재검수 워커 3개가 나눠 전부 읽었어요.
읽기 기록의 줄 번호로 빠진 줄이 없는 것을 확인했어요.
오케스트레이터는 FramedBlocks 전체, 가구·구리·조명 모드의 화면 문구와 설명, 나머지 모드의 이름 형태를 직접 읽고 수정한 값을 모두 확인했어요.

## 주요 수정 유형

- 바닐라 이름과 다르던 구리: `노출된 구리`→`약간 녹슨 구리`, `풍화된 구리`→`녹슨 구리`, `구리 조각 블록`→`조각된 구리`.
- 바닐라 이름과 다르던 다른 이름: `감압판`→`압력판`, `양초`→`초`, `작동 레일`→`활성화 레일`, `전동 레일`→`동력 레일`,
  `생성기가 실린`→`몬스터 생성기가 실린`, `금이 간`→`금 간`, `매달린 표지판`→`매다는 표지판`, `철쭉`→`진달래`.
- 깨진 글자: `명령 블록가 실린`→`명령 블록이 실린`.
- 뜻이 틀린 것: FramedBlocks `단색 프레임 방식`→`불투명 프레임 방식`, `수중 설치 가능 여부`→`물 채우기 가능 여부`,
  가구 자막 `미닫이 서랍`→`서랍`.
- 헷갈리는 색: Dyenamics Persimmon `감색`→`주홍색`. `감색`은 남색이라는 뜻도 있어 같은 모드의 Navy `남색`과 섞여 보였어요.
- 같은 말을 다르게 부르던 것: `보관 캐비닛`/`수납 캐비닛`, `전등`/`램프`, `화덕`/`화로대`.
- 번역투: `플레이어에게만 고체로 작용합니다`→`플레이어만 통과할 수 없습니다`, `블록이 보강됨 상태입니다`→`블록 보강 상태: 보강됨`.

## 이름을 바꾼 것

| 모드 | 영어 | 기존 | 수정 | 이유 |
|---|---|---|---|---|
| Everything is Copper | Exposed / Weathered ~ | 노출된 / 풍화된 ~ | 약간 녹슨 / 녹슨 ~ | 바닐라 이름 |
| Everything is Copper | Chiseled Copper | 구리 조각 블록 | 조각된 구리 | 바닐라 이름. `구리 조각`은 Copper Nugget |
| Everything is Copper | Weathering Station | 풍화 처리대 | 산화 처리대 | 구리를 녹슬게 하는 블록 |
| Dyenamics 계열, Create: Dragons Plus | Persimmon ~ | 감색 ~ | 주홍색 ~ | `감색`은 남색이라는 뜻도 있음 |
| Dyenamics 계열 | ~ Candle, Super Candle Base | ~ 양초, 대형 양초 받침 | ~ 초, 대형 초 받침 | 바닐라와 The Bumblezone 이름 |
| Dyenamics and Friends | Gold ~ Candle Holder | 금 호박색 촛대 | 호박색 금 촛대 | 금빛 색 이름처럼 읽힘 |
| Additional Lights | ~ Lamp | ~ 전등 | ~ 램프 | 다른 모드와 통일 |
| Additional Lights | ~ Fire Pit | ~ 화덕 | ~ 화로대 | Supplementaries와 통일 |
| Refurbished Furniture | ~ Storage Cabinet | ~ 보관 캐비닛 | ~ 수납 캐비닛 | 주방 수납 캐비닛과 통일 |
| Refurbished Furniture | Azalea Hedge | 철쭉 생울타리 | 진달래 생울타리 | 바닐라 이름 |
| FramedBlocks | Framed Pane | 프레임 판유리 | 프레임 유리판 | 바닐라 이름 |
| FramedBlocks | Framed Floor / Wall Board | 프레임 바닥 판 / 담장 판 | 프레임 바닥판 / 벽판 | Wall은 담장이 아니라 벽 |
| FramedBlocks | Framing Saw Pattern | 프레임 절단기 형판 | 프레임 절단기 패턴 | AE2 패턴처럼 제작법을 담는 아이템 |

## 판단 기록

- Refurbished Furniture의 `Crate`는 `참나무 상자`로 뒀어요. 같은 이름이 다른 모드에 없고 다른 모드의 Crate도 대부분 `상자`예요.
- Additional Lights의 AlTorch는 `~ 횃불 장식`으로 뒀어요. `~ 횃불`로 바꾸면 Silent Gear의 `돌 횃불`과 이름이 같아져요.
- FramedBlocks의 Phantom Paste는 `유령 페이스트`로 뒀어요. 팬텀 막뿐 아니라 후렴과로도 만들고, 블록을 통과할 수 있게 하는 재료예요.
- Handcrafted 그림 `Nian Cat`은 무엇을 뜻하는지 확실하지 않아 `니안 고양이`로 뒀어요.
- Xtones 무늬 이름은 고유명이라 원문을 유지했어요.
- Chipped에 남은 `노출된`, `풍화된` 구리는 41-4에서 고쳐요.

## 검증

언어 검증과 누적·안정판·진단 검증을 적용 전과 후에 모두 통과했어요.
게임에는 고친 10파일을 썼고, 저장소와 바이트가 같아요. 이전 파일은 `temp/backups/20261223_155621_288531/`에 있어요. 게임 화면은 확인하지 않았어요.
