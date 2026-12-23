# 품질 재검수 39순위 · 생물 군계·구조물·몹

기준 커밋 `b34c8b82`의 8.1 산출물을 현재 JAR의 영어 원문과 다시 대조했어요. 첫 재검수이고 38~39순위를 한 번에 진행했어요.
배포 번호는 올리지 않았어요.

## 범위와 결과

| 대상 | 검토 | 수정 | 유지 |
|---|---:|---:|---:|
| `biomeswevegone` | 1,169키 | 227 | 942 |
| `regions_unexplored` | 836키 | 96 | 740 |
| `dungeons_arise` | 120키 | 53 | 67 |
| `betterdungeons` | 86키 | 35 | 51 |
| `bettermineshafts` | 60키 | 23 | 37 |
| `betterdeserttemples` | 13키 | 6 | 7 |
| `betterendisland` | 13키 | 7 | 6 |
| `betterwitchhuts` | 4키 | 1 | 3 |
| `betterfortresses` | 4키 | 1 | 3 |
| `betterstrongholds` | 11키 | 2 | 9 |
| `betteroceanmonuments` | 4키 | 1 | 3 |
| `betterjungletemples` | 11키 | 2 | 9 |
| `repurposed_structures` | 163키 | 14 | 149 |
| `mvs` | 7키 | 2 | 5 |
| `mns` | 7키 | 2 | 5 |
| `mss` | 7키 | 2 | 5 |
| `mes` | 7키 | 2 | 5 |
| `endermanoverhaul` | 135키 | 41 | 94 |
| `creeperoverhaul` | 62키 | 2 | 60 |
| `livingthings` | 107키 | 30 | 77 |
| `variantsandventures` | 122키 | 84 | 38 |
| 언어 합계 | 2,948키 | 633 | 2,315 |
| 안내서 Living Things | 41파일 | 39 | 2 |

이름이 대부분이고 문장이 짧아 워커 없이 오케스트레이터가 직접 봤어요. 고친 문구는 원문과 나란히 다시 읽었고, 유지한 문구는 번역투 검사와 무작위 표본으로 확인했어요.
새로 번역한 키는 없어요. 퀘스트는 `building_tips`의 관련 문장을 확인했고 바꿀 이름이 없었어요.

## 주요 수정 유형

- 바닐라 표기: `감압판`→`압력판`, `흰색`→`하얀색`, `줄기`(버섯)→`자루`, `꽃피는`→`꽃 핀`, `생물군계`→`생물 군계`, `탐험 지도`→`탐험가 지도`, 몹 자막 `다침`→`상처를 입음`.
- 나침반과 맞춘 구조물 이름: When Dungeons Arise와 Explorer's Compass가 같은 구조물을 다르게 부르던 것을 하나로 맞췄어요.
- `생성`과 `스폰`: Variants & Ventures와 Enderman Overhaul에서 몹이 나타나는 뜻은 `스폰`, 구조물과 몬스터 생성기는 `생성`으로 나눴어요.
- YUNG's 모드의 두 줄로 나뉜 툴팁: 줄마다 따로 옮겨 뜻이 끊기던 것을 이어지는 문장으로 다시 썼어요.
- 발전 과제 설명: `~하기`, `~모으기`를 `~하세요`로 맞췄어요.
- Living Things 안내서: `125하트`→`하트 125칸`, `생~고기`→`익히지 않은 ~고기`, `제련하면`→`구우면`.

## 이름을 바꾼 것

| 모드 | 영어 | 기존 | 수정 | 이유 |
|---|---|---|---|---|
| Oh The Biomes We've Gone | Sakura ~ | 벚나무 ~ | 왕벚나무 ~ | 바닐라 Cherry `벚나무`와 이름이 같았음 |
| Oh The Biomes We've Gone | Aspen ~ | 아스펜 ~ | 사시나무 ~ | Productive Trees·Bees, 퀘스트와 통일 |
| Oh The Biomes We've Gone | Quicksand | 유사 | 모래늪 | `비슷함`으로 읽힘 |
| Oh The Biomes We've Gone | Water Silk | 물실크 | 해캄 | 한국어 이름이 있음 |
| Oh The Biomes We've Gone | Weeping Milkcap | 눈물젖버섯 | 배젖버섯 | 한국어 이름이 있음 |
| Oh The Biomes We've Gone | Poison Ivy | 독성 담쟁이덩굴 | 독담쟁이 | 식물 이름답게 |
| Oh The Biomes We've Gone | Overgrown ~ | 뒤덮인 ~ | 풀로 뒤덮인 ~ | 무엇에 덮였는지 안 보임 |
| Regions Unexplored | Joshua ~ | 여호수아나무 ~ | 조슈아나무 ~ | 널리 쓰는 나무 이름 |
| Regions Unexplored | Raw Redstone Block | 원시 레드스톤 블록 | 레드스톤 원석 블록 | 용어집의 `~ 원석` |
| When Dungeons Arise | Illager ~ | 약탈자 ~ | 우민 ~ | 약탈자는 Pillager. 바닐라 이름 |
| When Dungeons Arise | Infested Temple | 감염된 사원 | 벌레 들끓는 사원 | 나침반 이름과 통일 |
| When Dungeons Arise | Mining System / Mining Complex | 채굴 시설 / 채굴 단지 | 광산 시설 / 광업 단지 | 나침반 이름과 통일 |
| When Dungeons Arise | Scorched Mines | 불타버린 광산 | 그을린 광산 | 나침반 이름과 통일 |
| When Dungeons Arise | Aviary | 새장 | 새 사육장 | 건물 이름 |
| Repurposed Structures | Ocean ~ | 해양 ~ | 바다 ~ | 바닐라 생물 군계 이름 |
| YUNG's Better Mineshafts | Ore Deposit | 광상 | 광석 매장지 | 용어집 |
| Living Things | Raw ~ Meat | 생~고기 | 익히지 않은 ~고기 | 바닐라 `익히지 않은 소고기` |

## 다른 모드에 맞춘 것

- BiblioBiomes 628키: `왕벚나무`, `조슈아나무`, `하얀색 맹그로브나무`, `사시나무`.
- Productive Bees 4키, Create: Dragons Plus 2키(`모래늪`), Explorer's Compass 2키(`사시나무 저택`).
- 네 모드는 범위 파일의 `name_sync_only`에 적었어요. BiblioWoods에는 옛 이름이 없어요.

## 남은 것

- `감압판`이 41순위 모드에 남아 있어요: `dyenamicsandfriends` 36, `luminax` 32, `framedblocks` 11, `everythingcopper` 8. 그 순위에서 고쳐요.

## 검증

언어·안내서 검증과 누적·안정판·진단 검증을 적용 전과 후에 모두 통과했어요.
38~39순위를 함께 적용해 게임에는 68파일을 썼고, 저장소와 바이트가 같아요. 게임 화면은 확인하지 않았어요.
