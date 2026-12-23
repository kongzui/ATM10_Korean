# 품질 재검수 31순위 · 소형 자동화

기준 커밋 `338f448e`의 8.1 산출물을 현재 JAR과 팩 퀘스트의 영어 원문과 다시 대조했어요. 첫 재검수이고 31~34순위를 한 번에 진행했어요.
배포 번호는 올리지 않았어요.

## 범위와 결과

| 대상 | 검토 | 수정 | 유지 |
|---|---:|---:|---:|
| `hostilenetworks` | 296키 | 20 | 276 |
| `modularrouters` | 371키 | 114 | 257 |
| `pylons` | 94키 | 15 | 79 |
| `laserio` | 97키 | 23 | 74 |
| `mffs` | 188키 | 9 | 179 |
| `xycraft_core`, `xycraft_machines`, `xycraft_world`, `xycraft_override` | 790키 | 55 | 735 |
| 퀘스트 `hostile_neural_networks`, `modular_router`, `pylons`, `xycraft` | 170키 | 43 | 127 |
| 안내서(Patchouli) Modular Routers, LaserIO, MFFS | 150파일 | 120 | 30 |
| MFFS 위키(Oracle Index) | 268문장 | 25 | 243 |

이름은 대응표를 먼저 정해 맞추고(언어 34키) 문장은 워커가 나눠 고쳤어요. 오케스트레이터가 고친 문구를 원문과 나란히 모두 읽고, 유지한 문구는 번역투 검사와 무작위 표본으로 확인했어요. 새로 번역한 키는 없어요.

## 주요 수정 유형

- 안내서와 화면의 이름이 달랐던 곳: LaserIO `라운드 로빈`→`순환 분배`, `로직 칩`→`논리 칩`, 설정 화면의 `회수기`·`파괴기`→모듈 이름.
- 오역: MFFS 제목 `구성 요소 제작`→`제작 재료`, LaserIO `Priority` 우선 사항→우선순위.
- LaserIO의 켜고 끄는 값은 화면이 `진실`/`거짓`, 안내서가 `켜기`/`끄기`였어요. 둘 다 `켜짐`/`꺼짐`으로 맞췄어요.
- 의문문이던 Modular Routers 설정 이름(`표시할까요?`)을 명사형으로 정리.
- Hostile Neural Networks 메시지에서 목록과 개수의 순서가 뒤바뀌어 뜻이 달라지던 두 줄.

## 이름을 바꾼 것

| 모드 | 영어 | 기존 | 수정 | 모드 한국어 | 이유 |
|---|---|---|---|---|---|
| Modular Routers | Modular Router | 모듈러 라우터 | 모듈식 라우터 | 모듈식 라우터 | 모드 이름으로 되돌림 |
| Modular Routers | Puller Module | 풀러 모듈 | 끌어오기 모듈 | 풀러 모듈 | 무엇을 하는지 안 보이는 음역 |
| Modular Routers | Void Module | 공허 모듈 | 제거 모듈 | 공허 모듈 | 아이템을 없애는 기능 |
| MFFS | Biometric Identifier | 생체 인식 식별기 | 생체 인식기 | - | 같은 뜻이 겹침 |
| MFFS | Anti-Spawn Module | 생성 차단 모듈 | 스폰 차단 모듈 | - | 용어집의 `스폰` |
| XyCraft | Buffer | 완충기 | 버퍼 | - | 충격 흡수 장치로 읽힘 |
| XyCraft | Flare / Flare Rod | 섬광탄 / 섬광 막대 | 조명탄 / 조명탄 막대기 | - | 눈을 멀게 하는 무기가 아니라 조명 |
| XyCraft | Mekanical ~ | 메카니즘 ~ | Mekanism 화학 물질 응축기 / 유체 증발기 | - | 공식 모드명 |
| XyCraft | Raw Aluminum / Dirty ~ Dust | 미가공 ~ / 오염된 ~ | 알루미늄 원석 / 불순물이 섞인 ~ | - | 바닐라, Mekanism과 같은 말 |
| XyCraft | Step Assist Module | 스텝 어시스트 모듈 | 자동 오르기 모듈 | - | 용어집 |
| XyCraft | Red Nether Bricks(색 변형 블록) | 붉은 네더 벽돌 | 빨간색 네더 벽돌 | - | 바닐라 `붉은 네더 벽돌`과 이름이 겹침 |

## 판단 기록

- `파일런`, `역장 프로젝터`, `방폭 업그레이드`는 뜻이 통해서 그대로 뒀어요.
- LaserIO 안내서의 `2.14 Billion`은 `21억 4천만`으로 적었어요.
- 한국어가 없던 항목의 번역 원본(`working/missing_translation/`, `working/compat_8_1/`)도 함께 고쳤어요.

## 검증

언어·퀘스트 검증과 누적·안정판·진단 검증을 적용 전과 후에 모두 통과했어요.
31~34순위를 함께 적용해 게임에는 347파일을 썼고, 저장소와 바이트가 같아요. 게임 화면은 확인하지 않았어요.
