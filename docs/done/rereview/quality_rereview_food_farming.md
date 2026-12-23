# 품질 재검수 36순위 · 음식·농업

기준 커밋 `71e14e90`의 8.1 산출물을 현재 JAR과 팩 퀘스트의 영어 원문과 다시 대조했어요. 첫 재검수이고 35~37순위를 한 번에 진행했어요.
배포 번호는 올리지 않았어요.

## 범위와 결과

| 대상 | 검토 | 수정 | 유지 |
|---|---:|---:|---:|
| `farmersdelight` | 479키 | 127 | 352 |
| `cookingforblockheads` | 260키 | 73 | 187 |
| `farmingforblockheads` | 55키 | 11 | 44 |
| `pamhc2crops` | 320키 | 71 | 249 |
| `pamhc2foodcore` | 203키 | 64 | 139 |
| `pamhc2foodextended` | 872키 | 185 | 687 |
| `pamhc2trees` | 158키 | 26 | 132 |
| `herbsandharvest` | 878키 | 99 | 779 |
| `merrymaking` | 474키 | 136 | 338 |
| `aquaculture` | 291키 | 12 | 279 |
| `sushigocrafting` | 109키 | 5 | 104 |
| `botanypots` | 238키 | 1 | 237 |
| 퀘스트 `food_and_farming` | 92키 | 6 | 86 |
| 안내서 Herbs and Harvest | 16파일 | 13 | 3 |
| 안내서 Merrymaking | 48파일 | 33 | 15 |
| 안내서 Sushi Go Crafting | 15파일 | 8 | 7 |

음식과 작물 이름 대응표를 먼저 정해 모든 모드에 적용했어요. 고친 문구는 오케스트레이터가 원문과 나란히 모두 읽었고, 유지한 문구는 번역투 검사와
무작위 표본으로 확인했어요. 새로 번역한 키는 없어요.

## 주요 수정 유형

- 낱말만 보고 옮긴 이름: `Juicer` 무대 조명 담당자→착즙기, `Mulberry` 짙은 적자색→오디, `Winter Squash Crop` 겨울주키니 작물→겨울 호박 작물,
  `Plum Sapling` 매화 묘목→자두 묘목, `Date` 날짜→대추야자.
- 다른 재료가 같은 이름이던 것: `Cantaloupe` 멜론→칸탈루프, `Leek` 부추→리크, `Zucchini` 서양 호박→주키니, `Squash` 호박→땅콩호박.
- 같은 재료가 모드마다 다르던 것: 요거트/요구르트, 토마틸로/토마티요, 콩/대두, 시나몬/계피, 체더/체다, 겨자 씨앗/겨자씨, 사워 크림/사워크림.
- 바닐라 이름: `Melon`이 든 음식은 `수박`, 색은 `하얀색`(인수인계서에 적어 둔 `흰색 주방 모서리` 포함), `농지`→`경작지`.
- 설정 문장: `활성화되었을 때 ~ 제공합니다`→`켜면 ~ 생깁니다`처럼 짧게 다시 썼어요.

## 이름을 바꾼 것

| 모드 | 영어 | 기존 | 수정 | 모드 한국어 | 이유 |
|---|---|---|---|---|---|
| 여러 모드 | Apple Cider | 사과주, 사과 사이다 | 애플 사이더 | 사과주 | 술도 탄산음료도 아님. 두 가지로 갈려 있었음 |
| Farmer's Delight | Noodle Soup | 우동 | 국수 | 우동 | 특정 요리 이름이 아님 |
| Farmer's Delight | Mutton Wrap | 케밥 | 양고기 랩 | 케밥 | 원문과 다른 요리 |
| Farmer's Delight | Rice Bale | 볏짚 더미 | 벼 묶음 | 볏짚 더미 | 짚이 아니라 벼 이삭을 묶은 블록 |
| Cooking for Blockheads | Heating Unit | 난방 장치 | 가열 장치 | 난방 장치 | 방이 아니라 조리 기구를 데움 |
| Cooking for Blockheads | Toaster | 토스터기 | 토스터 | 토스터기 | 겹말 |
| Pam's HarvestCraft 2 | Sunchoke | 선초크 | 돼지감자 | - | 한국어 이름이 있음 |
| Pam's HarvestCraft 2 | Arrowroot | 화살뿌리 | 애로루트 | - | 낱말 직역 |
| Pam's HarvestCraft 2 | Rhubarb | 대황 | 루바브 | - | 약재가 아니라 식재료 |
| Pam's HarvestCraft 2 | Barrel Cactus | 배럴 선인장 | 통 선인장 | - | 지형 모드 두 개와 통일 |
| Herbs and Harvest | Cinnamon | 시나몬 | 계피 | - | Pam's와 통일. `시나몬 롤`만 예외 |
| Merrymaking | Candy Cane | 막대사탕 | 사탕 지팡이 | - | Aether, Macaw's Holidays와 통일 |
| Merrymaking | ~ Picket Fence | ~ 울타리 | ~ 말뚝형 울타리 | - | 일반 울타리와 이름이 같았음. Macaw's Fences와 통일 |

## 판단 기록

- `잡채`, `김밥`, `김치`처럼 한국 음식은 한국 이름을 그대로 썼어요. `Ramen`은 일본식이라 `라멘`으로 맞췄어요.
- 묘목은 `과일 이름 + 묘목`을 기본으로 하되, 바꾸면 뜻이 흐려지는 `감나무`, `배나무`, `호두나무`는 `~나무 묘목`으로 뒀어요(Productive Trees와 같음).
- Auroral의 `Glow-Leek`는 용어집에 확정된 `발광 대파`를 유지했어요.
- Merrymaking 방어구의 `Tier`는 `등급`으로 맞췄어요.

## 다른 모드에 맞춘 것

- Theurgy 원료 이름 6개(칸탈루프, 피칸, 루바브, 대두, 땅콩호박, 토마티요), Auroral `핫초코`→`핫 코코아`(언어와 안내서 3쪽).
- `농지`→`경작지`: Neo Vitae, The Bumblezone, Just Dire Things 안내서, 퀘스트 `immersive_engineering`·`mekanism_reactors`.

## 검증

언어·퀘스트·안내서 검증과 누적·안정판·진단 검증을 적용 전과 후에 모두 통과했어요.
35~37순위를 함께 적용해 게임에는 291파일을 썼고, 저장소와 바이트가 같아요. 게임 화면은 확인하지 않았어요.
