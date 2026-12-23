# 품질 재검수 33순위 · 기타 마법

기준 커밋 `338f448e`의 8.1 산출물을 현재 JAR과 팩 퀘스트의 영어 원문과 다시 대조했어요. 첫 재검수이고 31~34순위를 한 번에 진행했어요.
배포 번호는 올리지 않았어요.

## 범위와 결과

| 대상 | 검토 | 수정 | 유지 |
|---|---:|---:|---:|
| `forbidden_arcanus` | 288키 | 50 | 238 |
| `evilcraft`, `evilcraftcompat` | 657키 | 226 | 431 |
| `naturesaura` | 242키 | 38 | 204 |
| `rootsclassic` | 483키 | 122 | 361 |
| `reliquary` | 551키 | 180 | 371 |
| 퀘스트 `forbidden__arcanus`, `evilcraft`, `natures_aura` | 264키 | 124 | 140 |
| 안내서(Patchouli) Nature's Aura | 100파일 | 96 | 4 |
| 연동: `achapter_2r_6the_atm_star`, `chapter_2_the_star`, `mekanism_reactors` 퀘스트, KubeJS `tooltips.js` | - | 퀘스트 8, 툴팁 8줄 | - |

이름은 대응표를 먼저 정해 맞추고(언어 212키) 문장은 워커가 나눠 고쳤어요. 오케스트레이터가 고친 문구를 원문과 나란히 모두 읽고, 유지한 문구는 번역투 검사와 무작위 표본으로 확인했어요. 새로 번역한 키는 없어요.

## 주요 수정 유형

- Nature's Aura 책의 기계 번역 제목: `싸구려`(Baubles)→`장신구`, `출산율 증가`→`번식력 증가`, `품목 유통업체`→`아이템 분배기`,
  `아이템 땅볼`→`아이템 고정기`, `영혼타조의 갑옷`→`영혼걸음꾼의 갑옷`. 본문 이름을 실제 아이템 이름과 맞춤.
- EvilCraft 책: 연구자의 일기처럼 읽히게 다시 쓰고 `정령`을 `복수령`으로 통일.
- 오역: Reliquary `창의적인 비행`→`크리에이티브 비행`, `화염`(Blaze)→`블레이즈`, Roots Classic `비용 대비 더 많은 비용을 지불하세요`→`가성비 올리기`,
  `얼어붙은 고체`→`꽁꽁 얼음`, Forbidden & Arcanus `타락한 비전 수정`(Runic Attuned)→`룬 조율 비전 수정`.
- 원문에 없던 표현 삭제: 퀘스트 제목 `멍청이도 가능한 농사`.
- 바닐라 이름: `통나무`→`원목`, `스폰 알`→`생성 알`, `엔드 시티`→`엔드 도시`, `실크 터치`→`섬세한 손길`, `금이 간`→`금 간`.

## 이름을 바꾼 것

모드에는 원래 한국어가 없어서(Reliquary 일부 제외) 모두 프로젝트가 붙였던 이름이에요.

| 모드 | 영어 | 기존 | 수정 | 이유 |
|---|---|---|---|---|
| Forbidden & Arcanus | Polished Darkstone 계열 | 광택 ~ | 윤나는 ~ | 바닐라 `윤나는` |
| Forbidden & Arcanus | Gilded Chiseled Polished Darkstone | 금박 조각된 광택 다크스톤 | 금박을 입힌 조각된 윤나는 다크스톤 | `금박 조각`으로 읽힘 |
| Forbidden & Arcanus | Quantum Core / Injector | Quantum ~ | 양자 ~ | 같은 모드의 `양자 포획기`와 통일 |
| Forbidden & Arcanus | Crimson Stone | 크림슨 돌 | 진홍빛 돌 | 바닐라 `진홍빛` |
| Forbidden & Arcanus | Enhancer Relic / Bat Soup | Enhancer 유물 / Bat 수프 | 강화 유물 / 박쥐 수프 | 번역이 덜 됨 |
| EvilCraft | Blood Infuser | 블러드 주입기 | 피 주입기 | 다른 이름은 모두 `피` |
| EvilCraft | Environmental Accumulator | 환경 축전기 | 환경 축적기 | 전기를 모으지 않음 |
| EvilCraft | Vengeance ~ | 복수 ~ | 복수의 ~ | 여러 개라는 뜻으로 읽힘 |
| EvilCraft | Vengeance Focus / Essence | 복수 집중기 / 에센스 | 복수의 포커스 / 정수 | 용어집 |
| EvilCraft | Vein Sword | 광맥 검 | 핏줄 검 | 피 모드의 혈관 |
| EvilCraft | Nether Fish | 네더 물고기 | 네더 좀벌레 | 좀벌레(Silverfish) 말장난 |
| EvilCraft | Sceptre of Thunder / Spectral Glasses | 천둥의 홀 / 스펙트럴 안경 | 천둥의 지팡이 / 영체 안경 | 낯선 말, 음역 |
| EvilCraft | Blood Drop / Degraded | 피 드롭 / 황폐화됨 | 핏방울 / 황폐지 | 액체 한 방울, 생물 군계 이름 |
| EvilCraft | Dark Temple | 어둠의 사원 | 다크 신전 | 같은 모드의 `다크 ~`와 통일 |
| Nature's Aura | Ender Crate | 엔더 상자 | 엔더 궤짝 | 바닐라 엔더 상자와 이름이 겹침 |
| Nature's Aura | Hopper Enhancement | 호퍼 업그레이드 | 호퍼 강화기 | 옆에 놓는 장치. Upgrade가 아님 |
| Nature's Aura | Swamp Homi | 늪의 호미 | 늪의 친구 | 농기구로 읽힘 |
| Nature's Aura | Imperceptible Builder | 비가시 건축기 | 보이지 않는 건축기 | 쉬운 말 |
| Nature's Aura | Eye of the Blaze / Eir's Token | 불꽃의 눈 / Eir의 토큰 | 블레이즈의 눈 / 에이르의 토큰 | 네더 요새(블레이즈)를 찾는 눈 |
| Nature's Aura | Creational Catalyst | 생성 촉매 | 창조의 촉매 | 창조력을 다루는 장치 |
| Roots Classic | Pestle / Runic Focus | 막자 / 룬 초점 | 절굿공이 / 룬 포커스 | `절구`와 짝, 용어집 |
| Reliquary | Tipped Arrow | 물약 묻은 화살 | 물약이 묻은 화살 | 바닐라 이름 |

## 판단 기록

- `Tier N Forge`는 `N티어 대장간`으로 통일했어요. 모드 화면(`%s티어`)과 별 제작 챕터가 이미 이 표기예요. 전에는 `5등급`, `티어 5`, `3티어`가 섞여 있었어요.
- 퀘스트의 `영혼 나무`는 Productive Trees의 실제 이름인 `Soul Tree`로 적었어요.
- 퀘스트의 `Gilded Arcane Polished Darkstone`은 게임에 없는 이름이라 실제 블록인 `금박을 입힌 조각된 윤나는 다크스톤`으로 적었어요.
- `고급 제작기`(Exalted Crafter), `다크 ~`, `오라 캐시`는 유지했어요.
- 바닐라 `엔더 상자`를 가리키는 EvilCraft 문장은 그대로예요.

## 검증

언어·퀘스트 검증과 누적·안정판·진단 검증을 적용 전과 후에 모두 통과했어요.
31~34순위를 함께 적용해 게임에는 347파일을 썼고, 저장소와 바이트가 같아요. 게임 화면은 확인하지 않았어요.
