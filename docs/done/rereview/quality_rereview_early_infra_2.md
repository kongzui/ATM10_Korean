# 품질 재검수 5순위 재점검 · 초반 기반 도구·기계·물류

8.1-stable.14에서 끝낸 5순위를 기준 커밋 `671ff66a`의 산출물로 다시 검수했어요. "모드에 원래 있던 한국어도 같은 기준으로 심사한다"는
기준과 그 뒤에 바뀐 말투·용어를 적용했고 배포 번호는 올리지 않았어요. 지난 기록은 [이전 보고](quality_rereview_early_infra.md)에 있어요.

Sonnet 워커 둘이 도구·장비 11개 모드 846키와 저장·물류·전력 9개 모드 923키를 나눠 읽었어요. 오케스트레이터는 워커가 고친 94키를
전부 확인하고, 유지한 키도 원문과 나란히 훑었어요.

## 범위와 결과

| 네임스페이스 | 검토 | 수정 | 유지 |
|---|---:|---:|---:|
| `ironfurnaces` | 143 | 19 | 124 |
| `mininggadgets` | 85 | 24 | 61 |
| `buildinggadgets2` | 112 | 6 | 106 |
| `constructionstick` | 142 | 6 | 136 |
| `simplemagnets` | 46 | 0 | 46 |
| `ironjetpacks` | 42 | 0 | 42 |
| `bhc` | 66 | 2 | 64 |
| `toolbelt` | 13 | 0 | 13 |
| `easy_villagers` | 32 | 2 | 30 |
| `itemcollectors` | 19 | 0 | 19 |
| `mob_grinding_utils` | 146 | 5 | 141 |
| `functionalstorage` | 162 | 18 | 144 |
| `pocketstorage` | 28 | 0 | 28 |
| `enderstorage` | 8 | 0 | 8 |
| `pipez` | 84 | 6 | 78 |
| `moderndynamics` | 72 | 4 | 68 |
| `xnet` | 186 | 8 | 178 |
| `generatorgalore` | 75 | 4 | 71 |
| `energymeter` | 64 | 1 | 63 |
| `quarryplus` | 244 | 18 | 226 |
| 합계 | 1,769 | 123 | 1,646 |

모드 내장 한국어와 값이 같던 348키에서는 26키를 고쳤어요. 이름이 바뀐 Functional Storage 아이템 3개는 `storage` 챕터 설명 3곳도
함께 고쳤어요. KubeJS는 이 계열에 없어요.

수정본은 `working/quality_rereview/early_infra_2/`에 있어요. 지난 수정본과 겹치는 11키는 `early_infra`도 새 값으로 맞췄어요.

## 주요 수정 유형

- 방향이 거꾸로 읽히던 이름: Functional Storage의 Puller·Pusher 업그레이드 `꺼내기`·`넣기`→`가져오기`·`내보내기`. 서랍이 이웃에서
  아이템을 끌어오고 밀어내는 기능이에요.
- 오역: Modern Dynamics 전송 `주기`→`빈도`(값이 클수록 자주 옮김), `가득 참`→`막힘`, Mob Grinding Utils `경험치 배수 특이점 탱크`→
  `경험치 배수구 특이점 탱크`(배수는 몇 배로 읽힘), 몹 면봉 설명, 가시에 찔려 죽었을 때 상대 플레이어를 가시 주인으로 쓴 문장.
- 겹치거나 이어 붙이면 이상한 말: QuarryPlus `현재 채석기 모드 모드로`, Pipez 반전 필터 `아님 철 주괴`→`제외: 철 주괴`,
  XNet `추출 비활성화: 에너지 조건: 너무 낮음`→`추출 중지 조건: 에너지양이 너무 낮음`.
- 같은 형식으로 맞춘 이름: Mining Gadgets 업그레이드 23개를 `업그레이드: 배터리 1등급` 형식으로, Iron Furnaces 업그레이드 16개를
  다른 모드처럼 `돌 → 철 화로 업그레이드`로 바꿨어요.
- 조사와 띄어쓰기: `~를 생성합니다`→`~을(를) 생성합니다`, `%sFE/t`→`%s FE/t`.
- 말투: 농담 문장 4곳을 `~요`로, 할 일을 알리는 문장을 `~하세요`로 바꿨어요.

## 이름 결정

| 원문 | 기존 | 수정 | 근거 |
|---|---|---|---|
| Puller / Pusher Upgrade (Functional Storage) | 꺼내기 / 넣기 업그레이드 | 가져오기 / 내보내기 업그레이드 | 서랍 기준 방향이 거꾸로 읽혔음 |
| Configuration Tool (Functional Storage) | 구성 도구 | 설정 도구 | 이 도구의 `설정 모드`, 다른 모드의 `설정 도구`와 같은 말 |
| Quarry Plus / Old Quarry Plus | QuarryPlus / 구형 QuarryPlus | 채석기 플러스 / 구형 채석기 플러스 | `마커 플러스`·`펌프 플러스`와 같은 형식. 모드 이름 `QuarryPlus`는 유지 |
| Refinery Plus | 정유소 플러스 | 정유기 플러스 | 장소가 아니라 기계. Immersive Engineering·PneumaticCraft도 `정유기` |
| Upgrade: ~, Tier N (Mining Gadgets) | ~ 업그레이드 N단계 | 업그레이드: ~ N등급 | 원문 형식을 따르는 규칙 |
| ~ to ~ Furnace Upgrade | 돌에서 철 화로 업그레이드 | 돌 → 철 화로 업그레이드 | Sophisticated Storage·Generator Galore와 같은 표기 |
| XP Drain Singularity Tank | 경험치 배수 특이점 탱크 | 경험치 배수구 특이점 탱크 | `배수`가 몇 배로 읽힘 |
| Ultimate Pipe Upgrade | 궁극의 파이프 업그레이드 | 궁극 파이프 업그레이드 | Ultimate 등급은 `궁극` |
| Cycle Trades (Easy Villagers) | 거래 순환 | 거래 목록 바꾸기 | 누르면 주민의 거래 목록이 바뀌는 버튼 |
| Smoothed (Energy Meter) | 평활값 | 평균값 | 직전 구간을 함께 계산한 값. `순간값`과 짝 |
| The SNAP! / Squish (Building Gadgets 2 표시 방식) | 딱 맞추기! / 축소 | 핑거 스냅! / 찌그러뜨리기 | 표시 효과 이름의 뜻 |

고치지 않고 남긴 것이에요.

- QuarryPlus `청크 파괴자`(Chunk Destroyer), Functional Storage `점적석 업그레이드`(Dripping): 모드에 원래 있던 이름이고 뜻이 통해요.
  점적석 업그레이드는 제작법이 뾰족한 점적석·가마솥·용암 양동이예요.
- Pipez `가스 파이프`: 용어집의 `기체`는 Mekanism 계열에만 정해져 있어 내장 이름을 유지했어요.
- Mob Grinding Utils `엔티티 스포너`: 바닐라 몬스터 생성기와 다른 기계라 유지했어요.
- Construction Sticks 설정 `angel.tooltip`은 영어 원문이 파괴 업그레이드를 설명해요. 원문 오류로 보고 원문 뜻대로 두었어요.

## 분업 운영 기록

| 항목 | 결과 |
|---|---|
| 워커 | Sonnet 2개, 합계 약 33.9만 토큰, 동시에 약 2분 50초 |
| 워커 수정 | 94키, 형식 오류 0 |
| 오케스트레이터 | 91키 그대로 채택, 1키 문장 보정, 31키 추가, 2키 되돌림(`고체 블록`) |
| 워커가 놓친 것 | `경험치 배수` 뜻, `아님` 뒤에 이름이 붙는 필터, XNet 조건 문장, 모드 간 화로 업그레이드 표기 |

## 검증과 적용

- 언어·퀘스트 반영 도구 오류 0, `verify_quality_rereview.py`, `verify_stable_release.py --version 8.1 --no-write` 통과. 게임 적용 뒤에도
  다시 돌렸어요.
- 게임이 꺼진 상태에서 언어 14파일과 `storage.snbt`를 선택 적용했어요. 계획 밖 변경은 없고 저장소와 게임 파일이 바이트까지 같아요.
  원래 파일은 `temp/backups/20261222_154604_205025/`에 있어요.
- 게임 화면은 직접 보지 못했어요. Mining Gadgets 개조 작업대의 업그레이드 이름, Pipez 반전 필터, XNet 조건 설명은 화면 확인이 필요해요.
