# 품질 재검수 38순위 · SecurityCraft·Supplementaries

기준 커밋 `b34c8b82`의 8.1 산출물을 현재 JAR의 영어 원문과 다시 대조했어요. 첫 재검수이고 38~39순위를 한 번에 진행했어요.
배포 번호는 올리지 않았어요.

## 범위와 결과

| 대상 | 검토 | 수정 | 유지 |
|---|---:|---:|---:|
| `securitycraft` | 1,564키 | 898 | 666 |
| `supplementaries` | 1,355키 | 539 | 816 |
| `amendments` | 108키 | 17 | 91 |
| 합계 | 3,027키 | 1,454 | 1,573 |

이름은 대응표로 먼저 정해 초안에 넣었고, 문장은 재검수 워커 5개가 파일 12개로 나눠 봤어요. 워커가 고친 문구는 오케스트레이터가 원문과 나란히 모두 읽었고,
유지한 문구는 번역투 검사와 무작위 표본으로 확인했어요. 새로 번역한 키는 없고 퀘스트 문구는 없어요.

## 주요 수정 유형

- 오역: SecurityCraft 원격 제어기 메시지 `지뢰는 원격 접속기로 나눕니다`→`지뢰를 원격 제어기에 연결했습니다`, 센트리 건 `Aggressive mode` 유휴 모드→공격 모드,
  보안 레드스톤 인터페이스의 `Frequency` 빈도→주파수, `Receiver` 수화기→수신.
- 명령어까지 번역한 문구: `/sc 연결`→`/sc connect`.
- 서로 바뀐 값: Supplementaries 스피커 블록의 채팅 메시지와 내레이터 메시지.
- 자리표시자 오류: Supplementaries `cage.fail_health`의 `%s%`→`%s`(원문에 `%`가 없음).
- 설정 문장: `~해야 합니까?`처럼 직역한 질문을 `~할지 정합니다`로, 문장이 길게 늘어진 설명서를 짧게 다시 썼어요.
- 용어집 표기: `디스펜서`→`발사기`, `번들`→`꾸러미`, `비콘`→`신호기`, `렌더링 거리`→`렌더 거리`, `적대적인 몹`→`적대적 몹`.
- 같은 대상을 다르게 부르던 것: `항아리`/`단지`, `흰`·`흰색`/`하얀색`, `열쇠 카드`/`키카드`, `감지기`/`스캐너`.

## 이름을 바꾼 것

| 모드 | 영어 | 기존 | 수정 | 이유 |
|---|---|---|---|---|
| SecurityCraft | Alarm | 알람 | 경보기 | 블록 이름. 소리는 `경보음` |
| SecurityCraft | Cage Trap | 새장 덫 | 철창 함정 | 사람을 가두는 함정. Trap은 `함정` |
| SecurityCraft | Retinal / Inventory Scanner, Scanner Door | 망막·인벤토리 감지기, 감지문 | 망막·인벤토리 스캐너, 스캐너 문 | Detector(`감지기`)와 구분 |
| SecurityCraft | Motion-Activated Light | 모션등 | 동작 감지등 | 기능이 보이게 |
| SecurityCraft | Panic Button | 패닉 버튼 | 비상 버튼 | 음역 |
| SecurityCraft | Frame | 틀 | 액자 | 카메라 영상을 띄우는 벽걸이 |
| SecurityCraft | Codebreaker | 코드브레이커 | 암호 해독기 | 음역 |
| SecurityCraft | Incognito Mask | 시크릿 마스크 | 익명 마스크 | 원문에 없는 영어 |
| SecurityCraft | Harming Module | 손상 모듈 | 피해 모듈 | 블록이 망가진다는 뜻으로 읽힘 |
| SecurityCraft | Universal Key Changer | 범용 열쇠 변경기 | 범용 암호 변경기 | 열쇠가 아니라 암호를 바꾸는 도구 |
| SecurityCraft | Portable Tune Player | 휴대용 음정 플레이어 | 휴대용 멜로디 재생기 | 직역 |
| SecurityCraft | Security Sea Boat | 보안 바다 보트 | 해상 보안 보트 | 직역 |
| SecurityCraft | Block Pocket Wall | 블록 포켓 담장 | 블록 포켓 외벽 | 방을 이루는 벽. Railcraft `탱크 외벽`과 같은 기준 |
| SecurityCraft | Keypad Trapdoor | 암호 트랩 도어 | 키패드 다락문 | 바닐라 표기 |
| Supplementaries | ~ Awning | ~ 천막 | ~ 차양 | 창 위에 다는 가리개 |
| Supplementaries | Doormat | 구두 흙털개 | 현관 매트 | 낯선 말 |
| Supplementaries | Fire Pit | 불 구덩이 | 화로대 | 직역 |
| Supplementaries | Daub | 회반죽 | 흙반죽 | 회가 아니라 흙과 짚 |
| Supplementaries | Wicker Fence | 가지로 만든 울타리 | 고리버들 울타리 | 설명식 이름 |
| Supplementaries | Overencumbered | 과부하 | 과적 | 짐이 많아 느려지는 효과. 기계 `과부하`와 구분 |
| Supplementaries | Confetti Popper | 미니콘 폭죽 | 색종이 폭죽 | 뜻을 알 수 없음 |
| Supplementaries | Slice Map | 슬라이스 맵 | 단면 지도 | 음역 |
| Supplementaries | Cartographer's Quill | 지도 제작자의 만년필 | 지도 제작자의 깃펜 | 바닐라 `책과 깃펜` |
| Supplementaries | Flammable | 가연성 | 인화성 | Immersive Engineering, Eternal Starlight의 같은 효과와 통일 |
| Amendments | Wall Lantern | 벽등 | 벽 랜턴 | 바닐라 `랜턴` |
| Amendments | Double / Directional Cake | 겹 케이크 / 방위의 케이크 | 2단 케이크 / 방향 케이크 | 직역 |

SecurityCraft의 `Reinforced ~`, `~ Mine`, `Secret ~ Sign`은 바닐라 이름에 `강화된 ~`, `~ 지뢰`, `비밀 ~`을 붙이는 규칙으로 모두 다시 만들었어요
(`슬래브`→`반 블록`, `교수형 사인`→`매다는 표지판`).

## 판단 기록

- `블록 변경 감지기`(Block Change Detector)는 Scanner가 아니라서 `감지기`를 유지했어요.
- `황금 사과 마력 추출`은 숫돌로 마법이 부여된 황금 사과를 되돌리는 기능이라 `황금 사과 마법 제거`로 바꿨어요. 발전 과제 설명을 근거로 정했고 코드는 확인하지 않았어요.
- Supplementaries 설정 `random_adventurer_maps.max_search_radius.description`은 원문이 도로 표지판 설명을 그대로 붙여 넣은 것으로 보여요. 원문대로 옮겼어요.
- 태그 이름(`water_holder`, `pedestal_downright`, `slingshot_damageable` 등)은 이름만 보고 옮겼고 코드로 용도를 확인하지 않았어요.

## 다른 모드에 맞춘 것

- `천막`→`차양`: Dyenamics and Friends 18키. 범위 파일의 `name_sync_only`에 적었어요.
- SecurityCraft의 `강화된 유리`와 다른 모드의 `강화 유리`(Railcraft, Mekanism, XyCraft)는 서로 다른 블록이라 그대로 뒀어요.

## 검증

언어 검증과 누적·안정판·진단 검증을 적용 전과 후에 모두 통과했어요.
38~39순위를 함께 적용해 게임에는 68파일을 썼고, 저장소와 바이트가 같아요. 게임 화면은 확인하지 않았어요.
