# 진행 작업: ATM10 8.1 전체 번역 품질 재검수

순서와 기준은 [재검수 계획](docs/QUALITY_REREVIEW_PLAN.md), 규칙은 `AGENTS.md`를 따라요.
이번 요청은 계획의 순서대로 이미 번역된 계열을 다시 검수하는 작업이에요. 계열 하나가 끝날 때마다
검증·커밋·적용하고 계획의 진행 현황을 갱신해요. 신규 번역과 보조 번역 코드는 범위 밖이에요.

3순위부터는 Opus 오케스트레이터와 Sonnet 워커 분업으로 진행해요. 준비·배정·검토 순서와 노하우는
[재검수 계획의 분업 진행](docs/QUALITY_REREVIEW_PLAN.md), 워커 지시문은
[REREVIEW_WORKER_BRIEF.md](docs/REREVIEW_WORKER_BRIEF.md), 대조 자료 도구는
`scripts/rereview_worker_kit.py`예요.

1~41순위 재검수가 모두 끝났어요. 8.1-stable.26까지 배포했고, 남은 것은 게임 화면 확인과 사용자 의견 반영이에요. 새 세션은 [인수인계서](docs/QUALITY_REREVIEW_HANDOFF.md)부터 읽어요.

## 건축·장식 모드 묶음 배포 · 8.1-stable.26

- [x] 재검수 41순위를 stable.26으로 묶고 안내, 이름 변경표 작성.
- [x] 누적 전체 검증, ZIP 두 개 생성, 게임에 버전 표시 적용.

[배포 안내](docs/releases/8.1-stable.26.md).

## 재검수 41순위 · 건축·장식 대량 변형

- [x] 31개 모드 45,467키를 네 묶음으로 나눠 계획에 기록.
- [x] 41-1 BiblioCraft 계열: 언어 22,431키를 전부 읽고 488키 수정, 검증, 2파일 적용.
- [x] 41-2 가구·색 블록·조명·유리 13개 모드: 언어 5,642키를 전부 읽고 553키 수정(이름 맞춤 7키 더), 검증, 10파일 적용.
- [x] 41-3 Macaw's 11개 모드: 언어 3,456키를 전부 읽고 417키와 퀘스트 1키 수정, 검증, 11파일 적용.
- [x] 41-4 Chipped·Chisel·Rechiseled: 언어 13,938키를 전부 읽고 4,407키 수정, 검증, 4파일 적용.
- [ ] 게임 화면 확인(BiblioCraft 시계 설정 화면, 타자기와 인쇄대, 자물쇠 메시지, FramedBlocks 툴팁과 절단기 화면, Macaw's 축제 장식 이름, Chipped 무늬 이름과 Rechiseled 끌 화면).
- [x] 8.1-stable.26에 포함.

재검수 보고: [41-1 BiblioCraft 계열](versions/8.1/reports/quality_rereview_building_biblio.md),
[41-2 가구·색 블록·조명·유리](versions/8.1/reports/quality_rereview_building_furniture.md),
[41-3 Macaw's](versions/8.1/reports/quality_rereview_building_macaws.md),
[41-4 Chipped·Chisel·Rechiseled](versions/8.1/reports/quality_rereview_building_chisel.md).

## 마을·음식·탐험 모드와 설정 화면 묶음 배포 · 8.1-stable.25

- [x] 재검수 35~40순위를 stable.25로 묶고 안내, 이름 변경표 작성.
- [x] 누적 전체 검증, ZIP 두 개 생성, 게임에 버전 표시 적용.

[배포 안내](docs/archive/releases/8.1-stable.25.md).

## 재검수 40순위 · 클라이언트 설정 UI

- [x] FancyMenu 편집기: 용어와 말투를 통일하고 언어 1,441키 수정.
- [x] Sodium Extra·Iris·Fzzy Config 등 설정 화면 모드: 언어 144키 수정.
- [x] 재검수·누적 전체 검증, 게임 종료 상태에서 7파일 선택 적용.
- [ ] 게임 화면 확인(비디오 설정의 Sodium Extra 항목, Iris 셰이더 팩 화면, FancyMenu 편집기의 긴 이름).
- [x] 8.1-stable.25에 포함.

재검수 보고: [클라이언트 설정 UI](versions/8.1/reports/quality_rereview_client_ui.md).

## 재검수 38~39순위 · SecurityCraft·Supplementaries, 생물 군계·구조물·몹

- [x] 38순위 SecurityCraft·Supplementaries·Amendments: 설명서와 설정 문장을 다시 써서 언어 1,454키 수정.
- [x] 39순위 생물 군계·구조물·몹 21개 모드: 이름을 바닐라와 나침반에 맞추고 언어 633키, Living Things 안내서 39파일 수정.
- [x] 바뀐 이름을 BiblioBiomes, Dyenamics and Friends 등 다른 모드 5개에도 맞춤(654키).
- [x] 재검수·누적 전체 검증, 게임 종료 상태에서 68파일 선택 적용.
- [ ] 게임 화면 확인(SecurityCraft 설명서와 블록 설정 화면, Supplementaries 설정, 나침반 구조물 이름, Living Things 안내서).
- [x] 8.1-stable.25에 포함.

재검수 보고: [SecurityCraft·Supplementaries](versions/8.1/reports/quality_rereview_security_supplementaries.md),
[생물 군계·구조물·몹](versions/8.1/reports/quality_rereview_biomes_structures_mobs.md).

## 재검수 35~37순위 · MineColonies 계열, 음식·농업, 기타 기술

- [x] 35순위 MineColonies 계열: 모드에 들어 있던 한국어를 전부 심사해 언어 2,148키 수정. 주민 대사 말투 통일.
- [x] 36순위 음식·농업: 음식과 작물 이름을 12개 모드에서 하나로 맞추고 언어 810키, 퀘스트 6키, 안내서 54파일 수정.
- [x] 37순위 기타 기술: 언어 1,113키, 퀘스트 74키, 안내서 176파일(CC 도움말 53개 포함), SFM 예제 5개, Little Big Redstone 위키 8문장 수정.
- [x] 바뀐 이름을 Theurgy, Auroral, Mekanism, Ender IO 등 다른 모드와 퀘스트 3챕터에도 맞춤. BiblioWoods에는 옛 이름이 없음을 확인.
- [x] 재검수·누적 전체 검증, 게임 종료 상태에서 291파일 선택 적용.
- [ ] 게임 화면 확인(MineColonies 주민 대사와 연구 화면, Railcraft 탱크 이름, RFTools 안내서, CC 도움말).
- [x] 8.1-stable.25에 포함.

재검수 보고: [MineColonies 계열](versions/8.1/reports/quality_rereview_minecolonies.md), [음식·농업](versions/8.1/reports/quality_rereview_food_farming.md),
[기타 기술](versions/8.1/reports/quality_rereview_other_tech.md).

## 기술·자동화·마법 모드 묶음 배포 · 8.1-stable.24

- [x] 재검수 27~34순위를 stable.24로 묶고 안내, 이름 변경표 작성.
- [x] 누적 전체 검증, ZIP 두 개 생성, 게임에 버전 표시 적용.
- [x] 단계 D 35순위 MineColonies 계열 재검수.

[배포 안내](docs/archive/releases/8.1-stable.24.md).

## 재검수 31~34순위 · 소형 자동화, Theurgy·Mahou Tsukai, 기타 마법, 8.1 신규 콘텐츠

- [x] 31순위 소형 자동화: 언어 236키, 퀘스트 43키, 안내서 120파일, MFFS 위키 25문장 수정.
- [x] 32순위 Theurgy, Mahou Tsukai: 기계 번역이 남아 있던 책과 설정을 다시 써서 언어 3,048키, 퀘스트 91키 수정.
- [x] 33순위 기타 마법: 언어 616키, 퀘스트 124키, Nature's Aura 책 96파일 수정.
- [x] 34순위 8.1 신규 콘텐츠: 언어 1,262키, 퀘스트 31키, 안내서 81파일 수정.
- [x] 바뀐 이름을 별 제작·원자로 퀘스트와 KubeJS 툴팁에도 맞춤. BiblioWoods에는 바뀐 이름이 쓰이지 않음을 확인.
- [x] 재검수·누적 전체 검증, 게임 종료 상태에서 347파일 선택 적용.
- [ ] 게임 화면 확인(Mahou Tsukai 책과 설정, Theurgy 책, Nature's Aura 책 제목, Neo Vitae 책).
- [x] 8.1-stable.24에 포함.

재검수 보고: [소형 자동화](versions/8.1/reports/quality_rereview_small_automation.md), [Theurgy·Mahou Tsukai](versions/8.1/reports/quality_rereview_theurgy_mahou.md),
[기타 마법](versions/8.1/reports/quality_rereview_other_magic.md), [8.1 신규 콘텐츠](versions/8.1/reports/quality_rereview_new_content_8_1.md).

## 재검수 27~30순위 · PneumaticCraft, Industrial Foregoing, Oritech, Integrated Dynamics

- [x] 27순위 PneumaticCraft: 언어 1,337키, 퀘스트 177키, 안내서 210파일 수정.
- [x] 28순위 Industrial Foregoing: 언어 181키, 퀘스트 37키, 안내서 46파일 수정.
- [x] 29순위 Oritech: 언어 549키, 퀘스트 25키 수정. 안내서 문서 165개는 원문에서 다시 쓰고 목차 20개의 기계 번역 교체.
- [x] 30순위 Integrated Dynamics 계열: 언어 7개 모드 1,177키, 퀘스트 18키 수정.
- [x] 바뀐 이름을 BiblioWoods, Productive Bees, Railcraft, Apotheosis, 다른 퀘스트 챕터에도 맞춤.
- [x] 재검수·누적 전체 검증, 게임 종료 상태에서 464파일 선택 적용.
- [ ] 게임 화면 확인(Oritech 안내서 목차, PneumaticCraft 프로그래머 화면, 멘릴나무 가구 이름).
- [x] 8.1-stable.24에 포함.

재검수 보고: [PneumaticCraft](versions/8.1/reports/quality_rereview_pneumaticcraft.md), [Industrial Foregoing](versions/8.1/reports/quality_rereview_industrial_foregoing.md),
[Oritech](versions/8.1/reports/quality_rereview_oritech.md), [Integrated Dynamics](versions/8.1/reports/quality_rereview_integrated_dynamics.md).

## 번역 누락 보충 · 8.1-stable.23

- [x] 모드 JAR 전체를 산출물과 대조해 번역 파일에 없던 화면 문구 5,645키 번역(4,911키는 화면에 영어로 나오던 것), 기존 값 86키 교정.
- [x] 한국어 책이 없던 안내서 8묶음 1,071문장 번역(Ice and Fire 괴물 도감 포함).
- [x] 투명 아이템 액자와 Apotheosis 정예 몹 이름, 관련 퀘스트 3키 통일.
- [x] 누적 전체 검증, 게임 종료 상태에서 343파일 선택 적용.
- [ ] 게임 화면 확인(괴물 도감 줄 넘침, 가이드 책 이름).
- [x] stable.23으로 배포. 누적 전체 검증, ZIP 두 개 생성, 게임에 버전 표시 적용.

[작업 보고](versions/8.1/reports/missing_translation.md), [배포 안내](docs/archive/releases/8.1-stable.23.md).

## 마법·모험·차원 모드 묶음 배포 · 8.1-stable.22

- [x] 18~26순위 재검수와 사용자 의견 반영 2를 stable.22로 묶음. 언어 44개 모드 9,051키, 퀘스트 20개 파일 1,112키, 안내서 문장과 KubeJS 문구 수정.
- [x] 배포 안내는 내부 순위 대신 "마법·모험·차원 모드의 어색한 문장·이름 정상화"로 설명.
- [x] 누적 전체 검증, ZIP 두 개 생성, 게임에 버전 표시 적용.
- [x] 단계 C 27순위 PneumaticCraft 재검수(위).

[배포 안내](docs/archive/releases/8.1-stable.22.md).

## 재검수 26순위 · Immersive Engineering

- [x] 언어 1,952키 가운데 351키, 퀘스트 245키 가운데 140키, 설명서 114쪽 가운데 110쪽 수정.
- [x] `고압`과 `HV`, `탄약통`과 `카트리지`처럼 섞인 이름을 하나로 맞추고 설명서 본문과 퀘스트 설명의 번역투를 다시 씀.
- [x] 재검수·누적 전체 검증, 게임 종료 상태에서 112파일 선택 적용.
- [x] 8.1-stable.22에 포함.

[재검수 보고](versions/8.1/reports/quality_rereview_immersive_engineering.md).

## 재검수 25순위 · Occultism

- [x] 언어 3,588키 가운데 2,769키, 퀘스트 164키 가운데 125키, 연동 모드 3개의 이름 158키와 공책 2파일 수정.
- [x] `영혼`과 `정령`, `내세석`과 `이계석`처럼 섞인 이름을 하나로 맞추고 정령 사전 본문과 퀘스트 설명을 다시 씀.
- [x] 재검수·누적 전체 검증, 게임 종료 상태에서 6파일 선택 적용.
- [x] 8.1-stable.22에 포함.

[재검수 보고](versions/8.1/reports/quality_rereview_occultism.md).

## 재검수 24순위 · 차원·보스 6종

- [x] 언어 6,621키 가운데 1,343키, 퀘스트 1,119키 가운데 393키, 연동 언어 160키와 다른 챕터 10키 수정.
- [x] 바닐라 이름 형식과 옛 용어를 맞추고, 뜻이 안 통하던 음역과 뒤바뀐 문구를 고침.
- [x] 재검수·누적 전체 검증, 게임 종료 상태에서 17파일 선택 적용.
- [x] 8.1-stable.22에 포함.

[재검수 보고](versions/8.1/reports/quality_rereview_dimensions.md).

## 재검수 23순위 · Ice and Fire

- [x] 언어 1,744키 가운데 1,028키(현수막 이름 347키 포함), 퀘스트 173키 가운데 115키, 가이드 4파일 가운데 2파일 수정.
- [x] `드빨간`, `원형극장`처럼 깨진 이름과 서로 뒤바뀐 이름을 고치고 퀘스트 설명을 다시 씀.
- [x] 재검수·누적 전체 검증, 게임 종료 상태에서 4파일 선택 적용.
- [x] 8.1-stable.22에 포함.
- [x] 한국어가 없던 괴물 도감 본문 81개는 번역 누락 보충 작업에서 번역.

[재검수 보고](versions/8.1/reports/quality_rereview_ice_and_fire.md).

## 재검수 22순위 · The Twilight Forest

- [x] 언어 2,061키 가운데 589키, 퀘스트 123키 가운데 67키(+다른 퀘스트 3키, 다른 모드 5개 14키) 수정.
- [x] 섞여 있던 몹·장소·블록 이름을 하나로 맞추고 원문과 다른 도움말, 사망 메시지, 설정 설명을 다시 씀.
- [x] 재검수·누적 전체 검증, 게임 종료 상태에서 8파일 선택 적용.
- [x] 8.1-stable.22에 포함.

[재검수 보고](versions/8.1/reports/quality_rereview_twilight.md).

## 사용자 의견 반영 2 · 녹은 ~, 석류석

- [x] 액체 이름 `용융 ~`을 `녹은 ~`, `가넷`을 `석류석`으로 통일하고 Just Dire Things 나뭇잎 농담을 다시 씀.
- [x] 누적 전체 검증, 게임 종료 상태에서 20파일 선택 적용.
- [x] 8.1-stable.22에 포함.

[수정 보고](versions/8.1/reports/quality_rereview_user_feedback_2.md).

## 재검수 21순위 · Iron's Spells 계열

- [x] 언어 4개 1,649키 가운데 559키, 퀘스트 213키 가운데 114키(+다른 퀘스트 2키, Productive Bees 1키) 수정.
- [x] 원문과 다르던 주문 설명과 사망 메시지를 다시 쓰고 비전·잿불·파이리움·구조물 이름을 통일.
- [x] 재검수·누적 전체 검증, 게임 종료 상태에서 6파일 선택 적용.
- [x] 8.1-stable.22에 포함.

[재검수 보고](versions/8.1/reports/quality_rereview_irons_spells.md).

## 재검수 20순위 · Ars Nouveau 계열

- [x] 언어 11개 4,274키 가운데 1,576키, 퀘스트 75키 가운데 28키(+다른 퀘스트 5키), 안내서 3파일 수정.
- [x] 뜻이 틀린 문양 설명을 바로잡고 마나 돌·유리 단지·포탑·워프·등급·마법사 이름을 하나로 통일.
- [x] 재검수·누적 전체 검증, 게임 종료 상태에서 17파일 선택 적용.
- [x] 8.1-stable.22에 포함.

[재검수 보고](versions/8.1/reports/quality_rereview_ars_nouveau.md).

## 재검수 19순위 · Just Dire Things

- [x] 언어 488키 가운데 74키, 퀘스트 165키 가운데 57키(+다른 퀘스트 5키), 안내서 165파일 가운데 121파일 171곳 수정.
- [x] `구`를 `점액`으로 바꾸고 업그레이드·형판 이름을 원문 형식으로 통일. 안내서의 깨진 치환 변수 복구.
- [x] 재검수·누적 전체 검증, 게임 종료 상태에서 125파일 선택 적용.
- [x] 8.1-stable.22에 포함.

[재검수 보고](versions/8.1/reports/quality_rereview_justdirethings.md).

## 재검수 18순위 · Silent Gear 계열

- [x] 언어 4개 1,453키 가운데 243키, 퀘스트 80키 가운데 29키, KubeJS 특성 2줄 수정.
- [x] 재료 이름(일렉트럼·용융·가넷·막대기)을 다른 모드와 통일하고 틀린 능력치·특성 설명을 바로잡음.
- [x] 재검수·누적 전체 검증, 게임 종료 상태에서 7파일 선택 적용.
- [x] 8.1-stable.22에 포함.

[재검수 보고](versions/8.1/reports/quality_rereview_silentgear.md).

## 품질 개선 묶음 배포 · 8.1-stable.21

- [x] 10~17순위 재검수와 1~9순위 재점검을 stable.21로 묶음. 언어 99개 모드 5,176키, 퀘스트 38개 파일 1,160키, 가이드북 문장과 KubeJS 문구 수정.
- [x] 배포 안내는 내부 순위 대신 "자주 쓰는 모드의 어색한 문장·이름 정상화"로 설명.
- [x] 누적 전체 검증, ZIP 두 개 생성, 게임에 버전 표시 적용.
- [x] 단계 C 18순위 Silent Gear 계열 재검수(아래).
- [x] 단계 C 19순위 Just Dire Things 재검수(아래).
- [x] 단계 C 20순위 Ars Nouveau 계열 재검수(아래).
- [x] 단계 C 21순위 Iron's Spells 계열 재검수(아래).
- [x] 단계 C 22순위 The Twilight Forest 재검수(아래).
- [x] 단계 C 23순위 Ice and Fire 재검수(아래).
- [x] 단계 C 24순위 차원·보스 6종 재검수(아래).
- [x] 단계 C 25순위 Occultism 재검수(아래).
- [x] 단계 C 26순위 Immersive Engineering 재검수(아래).

[배포 안내](docs/archive/releases/8.1-stable.21.md).

## 재검수 9순위 재점검 · Mystical Agriculture 퀘스트 · 8.1-stable.21

- [x] 퀘스트 277키를 다시 읽고 30키 수정. 딱딱해진 농담 3개, 옛 효과 이름 `신속` 5개, 빠진 뜻 3개와 번역투·용어 통일.
- [x] `기반재`를 `베이스`로 통일(Mystical Agriculture 3개, Ender IO 1개).
- [x] 재검수·누적 전체 검증, 게임 종료 상태에서 3파일 선택 적용.
- [x] 8.1-stable.21에 포함.

[재검수 보고](versions/8.1/reports/quality_rereview_mystical_2.md).

## 재검수 6순위 재점검 · Allthemodium·ATM 광물 · 8.1-stable.21

- [x] 언어 5개 2,662키 중 90키, 안내서 47필드 중 3필드 수정. 압축 블록 기본 이름 199개는 원래 블록 이름과 다시 대조해 고칠 곳 없음.
- [x] 차원 The Other를 `다른 ~`으로 옮긴 Ice and Fire 퀘스트 17곳을 `디 아더`로 교정, The Beyond를 `더 비욘드`로 통일(언어 2, 퀘스트 5).
- [x] 재검수·누적 전체 검증, 게임 종료 상태에서 8파일 선택 적용.
- [x] 9순위 퀘스트의 농담 말투 다시 보기 진행.

[재검수 보고](versions/8.1/reports/quality_rereview_atm_ores_2.md).

## 재검수 5순위 재점검 · 초반 기반 도구·기계·물류 · 8.1-stable.21

- [x] 언어 20개 1,769키 중 123키와 `storage` 퀘스트 설명 3곳 수정. 모드 내장 한국어와 같던 348키도 다시 심사해 26키 수정.
- [x] 방향이 거꾸로 읽히던 서랍 업그레이드 이름, 이어 붙이면 이상하던 필터·모드 문장, 모드마다 달랐던 업그레이드 이름 형식 정리.
- [x] 재검수·누적 전체 검증, 게임 종료 상태에서 15파일 선택 적용.
- [x] 6순위 재점검 진행.

[재검수 보고](versions/8.1/reports/quality_rereview_early_infra_2.md).

## 재검수 4순위 재점검 · 인벤토리·정보·가이드 UI · 8.1-stable.21

- [x] 언어 20개 2,443키 중 197키 수정. 모드 내장 한국어와 같던 111키도 다시 심사해 18키 수정.
- [x] 피해 공식·확률이 틀린 설명, 받침이 안 맞는 조사 5곳, 화면에 남던 영어 `s` 2곳 교정.
- [x] 재검수·누적 전체 검증, 게임 종료 상태에서 14파일 선택 적용.
- [x] 5순위 재점검 진행.

[재검수 보고](versions/8.1/reports/quality_rereview_info_ui_2.md).

## 재검수 3순위 재점검 · Sophisticated 계열 · 8.1-stable.21

- [x] 언어 4개 1,137키 중 188키와 `storage` 퀘스트 설명 1곳 수정. 모드 내장 한국어와 같던 291키도 다시 심사해 45키 수정.
- [x] 정반대로 번역된 압축 버튼 1개 교정, 헷갈리던 블록 이름과 통·상자 부위 이름 정리.
- [x] 재검수·누적 전체 검증, 게임 종료 상태에서 3파일 선택 적용.
- [x] 4순위 재점검 진행.

[재검수 보고](versions/8.1/reports/quality_rereview_sophisticated_2.md).

## 재검수 2순위 재점검 · 항상 보는 공통 UI · 8.1-stable.21

- [x] 언어 13개 4,841키 중 291키 수정.
- [x] 인벤토리 왼쪽 위 톱니바퀴(FTB Library)가 영어로 나오던 문제를 확인하고 113키 새로 번역.
- [x] 나침반에서 영어로 나오던 구조물 22개 이름 추가, 모드 파일끼리 다르던 이름 4개 통일.
- [x] 재검수·누적 전체 검증, 게임 종료 상태에서 16파일 선택 적용.
- [x] 3순위 재점검 진행.

[재검수 보고](versions/8.1/reports/quality_rereview_common_ui_recheck.md).

## 재검수 1순위 재점검 · 팩 공통 진행 퀘스트 · 8.1-stable.21

- [x] 모드 내장 한국어도 같은 기준으로 심사하는 규칙을 지침·워커 지시문·용어집에 반영.
- [x] 퀘스트 2,023키 중 283키, KubeJS 6파일 중 3파일 10줄 수정, 영어로 보이던 언어 키 154개 새로 번역.
- [x] Mekanism Ponder 화면이 언어 파일을 먼저 쓰는 것을 확인하고 한국어 키 78개 추가.
- [x] 재검수·누적 전체 검증, 게임 종료 상태에서 21파일 선택 적용.
- [x] 2순위를 같은 방법으로 다시 검수.

[재검수 보고](versions/8.1/reports/quality_rereview_pack_progress_2.md).

## 재검수 8순위 재점검 · Mekanism 계열 · 8.1-stable.21

- [x] 언어 5,216키 중 573키, 퀘스트 468키 중 143키, Ponder 9파일 중 5파일 14줄 수정.
- [x] 딱딱해진 농담 말투, 뜻이 틀린 설명, 화면과 다른 이름, 설정 화면 문장 틀 정리.
- [x] `중력 조작 기구`·`자력 기구`를 모드 내장 한국어로 되돌림.
- [x] 뜻이 틀린 내장 이름 4개를 `가위질 기구`·`유압 추진 기구`·`레이저 분산 기구`·`홀라움`으로 교체.
- [x] 재검수·누적 전체 검증, 게임 종료 상태에서 13파일 선택 적용.
- [ ] 9순위 퀘스트의 농담 말투 다시 보기.

[재검수 보고](versions/8.1/reports/quality_rereview_mekanism_2.md).

## 재검수 7순위 재점검 · Applied Energistics 2와 애드온 · 8.1-stable.21

- [x] 언어 2,099키 중 139키, 퀘스트 266키 중 45키, 가이드 223파일 중 86파일 209곳 수정.
- [x] 딱딱해진 농담 말투, 빠진 문장, 깨져 보이던 수량 표시와 갈린 이름 정리.
- [x] 재검수·누적 전체 검증, 게임 종료 상태에서 95파일 선택 적용.
- [x] 단계 B의 마지막 일인 Mekanism 재점검 진행.

[재검수 보고](versions/8.1/reports/quality_rereview_ae2_2.md).

## 재검수 17순위 · Draconic Evolution · 8.1-stable.21

- [x] 언어 735키 중 261키, 퀘스트 254키 중 54키와 Apotheosis 퀘스트 1키 수정.
- [x] `용검`·`원자로 안정기`처럼 갈린 이름과 뒤바뀐 수치·오역 정리.
- [x] 재검수·누적 전체 검증, 게임 종료 상태에서 3파일 선택 적용.
- [x] 단계 B의 AE2·Mekanism 재점검 진행.

[재검수 보고](versions/8.1/reports/quality_rereview_draconic.md).

## 재검수 16순위 · Modern Industrialization 계열 · 8.1-stable.21

- [x] 언어 2,230키 중 238키, 퀘스트 183키 중 28키, 가이드 39파일 중 34파일 138곳 수정.
- [x] 두 이름으로 갈린 기계와 뜻이 틀린 재료 이름을 정리.
- [x] 사용자 판단으로 `폭발내성`과 `국가가 허락한 유일한 복제`를 되돌리고 워커 지시문에 판단 기준 추가.
- [x] 재검수·누적 전체 검증, 게임 종료 상태에서 42파일 선택 적용.
- [x] 8.1-stable.21에 포함.
- [x] 17순위 Draconic Evolution 진행.

[재검수 보고](versions/8.1/reports/quality_rereview_modern_industrialization.md).

## 재검수 15순위 · 전력(Powah·Flux·Extreme Reactors·Ender IO) · 8.1-stable.21

- [x] 언어 1,540키 중 104키, 퀘스트 110키 중 18키, 가이드 121파일 중 40파일 80곳 수정.
- [x] `소울라리움`·`몬스터 생성기`·`압력판`·`옐로륨 원석`을 Productive Bees·압축 블록·다른 퀘스트까지 통일.
- [x] 재검수·누적 전체 검증, 게임 종료 상태에서 52파일 선택 적용.
- [x] 8.1-stable.21에 포함.
- [x] 사용자 판단으로 Vibrant 표기를 `활기찬`으로 되돌림, 동작 문자열·고유명사 병기 지침 추가.

[재검수 보고](versions/8.1/reports/quality_rereview_power.md).

## 재검수 14순위 · Productive Bees·Trees · 8.1-stable.21

- [x] 언어 5,326키 중 1,991키, 퀘스트 721키 중 247키, 가이드 112파일 중 63파일 수정.
- [x] 번역이 빠져 있던 `productivelib` 업그레이드 이름·안내 27키 추가.
- [x] 재검수·누적 전체 검증, 게임 종료 상태에서 71파일 선택 적용.
- [x] 8.1-stable.21에 포함.

[재검수 보고](versions/8.1/reports/quality_rereview_productive.md).

## 재검수 13순위 · Create 계열 · 8.1-stable.21

- [x] 워커 초안 전체 검토와 보정. 언어 4,987키 중 713키, 퀘스트 189키 중 28키 수정.
- [x] 설명·발전 과제·퀘스트 속 이름을 실제 아이템 이름과 대조해 통일.
- [x] 재검수·누적 전체 검증, 게임 종료 상태에서 7파일 선택 적용.
- [x] 8.1-stable.21에 포함.

[재검수 보고](versions/8.1/reports/quality_rereview_create.md).

## 재검수 10~12순위 · Apotheosis, Artifacts·Relics, Refined Storage · 8.1-stable.21

- [x] 언어 4,605키, 퀘스트 627키, 가이드 126파일 검토. 언어 792키, 퀘스트 135키, 가이드 21파일 수정.
- [x] 사용자 의견에 따라 퀘스트 농담 문장 51개를 해요체로 되돌리고 말투 지침을 `AGENTS.md`에 추가.
- [x] 계열별 검증과 `verify_quality_rereview.py` 통과, 표시 경로 감사와 Step Crafter 검수 기록 갱신.
- [x] 게임을 끈 뒤 `verify_stable_release.py --version 8.1 --no-write` 통과와 41파일 선택 적용.
- [x] 8.1-stable.21에 포함.

[재검수 보고](versions/8.1/reports/quality_rereview_10_12.md).

## 글꼴 자글거림 개선 · 8.1-stable.20

- [x] 원인 확인(72px 글자를 최근접 샘플링으로 축소)과 글자 셰이더 2개 작성.
- [x] 그래픽카드에서 컴파일·배율별 화질·속도 시험, 사용자가 8.1 게임 화면에서 확인.
- [x] 누적 전체 검증, stable.20 ZIP 두 개 생성, 게임 적용(빠져 있던 Auroral·Neo Vitae 포함).
- [ ] 셰이더팩을 켠 상태와 다른 그래픽카드에서 확인.

[작업 보고](versions/8.1/reports/text_shader.md). 이후 10~12순위를 진행했어요.

## 사용자 제보 수정 · 8.1-stable.19

- [x] 네더 시련 금고 열쇠 불일치 원인 확인(금고만 한국어, 전리품은 영어)과 전리품 열쇠 이름 연동.
- [x] 산출물이 바꾼 금고 10개의 열쇠를 실제 전리품과 대조(Dungeons Arise 정상).
- [x] 퀘스트 `&` 표기 오류 13키와 Forbidden & Arcanus 음역 2곳 수정, `& 이스케이프 오류` 검증 추가.
- [x] Modern UI + AE2 가이드 글자 겹침 주의를 배포 안내·README에 기록.
- [x] 재검수·누적 전체 검증, stable.19 ZIP 두 개 생성, 게임 적용.
- [ ] 게임 화면에서 금고 열기와 퀘스트 `&` 표시 확인.

[수정 보고](versions/8.1/reports/quality_rereview_user_feedback.md). 다음 계열은 10순위 Apotheosis 계열·Gateways예요.

## 재검수 9순위 · Mystical Agriculture · 8.1-stable.18

- [x] Sonnet 워커 2개 병렬(mysticalagriculture, Agradditions+퀘스트)로 언어 849키, 퀘스트 277키, 작물 설정 13파일 검토.
- [x] 언어 60키, 퀘스트 140키, 작물 설정 3파일 수정. ATM의 별 퀘스트의 `경험치 정수`를 `경험치 에센스`로 연동.
- [x] 워커를 부르기 전에 에센스·등급·마법 부여기·기계 프레임 등 표기를 정하고 용어집에 8개 기록.
- [x] 챕터명 `신비농업`은 1순위에서 해결된 것을 확인(산출물 0곳, 옛 병합 파일만 남음).
- [x] 재검수·누적 전체 검증, stable.18 ZIP 두 개 생성, 게임 종료 상태에서 8파일 선택 적용.
- [ ] 보고서의 남은 확인 항목(원문 오류 2, 이름 후보 2, 다른 계열로 넘긴 표기), 게임 화면 확인.

[재검수 보고](versions/8.1/reports/quality_rereview_mystical.md). 다음 계열은 10순위 Apotheosis 계열·Gateways예요.

## 재검수 8순위 · Mekanism 계열 · 8.1-stable.17

- [x] Sonnet 워커 7개 병렬(mekanism 3분할, generators+tools, 애드온 5개, 퀘스트 2)로 8개 모드 언어 5,216키, 퀘스트 468키, KubeJS 툴팁 검토.
- [x] 언어 1,398키, 퀘스트 296키, KubeJS 1줄 수정. 기초 전력 퀘스트의 `에틸렌`을 `에텐`으로 연동.
- [x] 워커끼리 갈린 용어(Fluid·모듈 이름·Injection 등)를 오케스트레이터가 정해 용어집에 16개 기록.
- [x] 재검수·누적 전체 검증, stable.17 ZIP 두 개 생성, 게임 종료 상태에서 12파일 선택 적용.
- [x] 재점검에서 Mekanism Ponder 표기와 보고서의 남은 확인 항목 정리.
- [ ] 게임 화면 확인.

[재검수 보고](versions/8.1/reports/quality_rereview_mekanism.md). 다음 계열은 9순위 Mystical Agriculture였어요.

## 재검수 7순위 · Applied Energistics 2와 애드온 · 8.1-stable.16

- [x] Sonnet 워커 8개 병렬(언어·퀘스트 2, GuideME 가이드 6)로 17개 모드 언어 2,099키, 퀘스트 266키, 가이드 223파일 검토.
- [x] 언어 42키, 퀘스트 24키, 가이드 129파일 263곳 수정. 압축 블록 천령 금속 27키 연동.
- [x] 가이드 조각 교체 도구(`quality_rereview_guides.py`)와 가이드 대조 파일 생성, 누적 검증의 마크다운 검사 추가.
- [x] 재검수·누적 전체 검증, stable.16 ZIP 두 개 생성, 게임 종료 상태에서 140파일 선택 적용.
- [ ] 기존 AE2 전용 검증기 8.1 기준 갱신, 보고서의 남은 확인 항목, 게임 화면 확인.

[재검수 보고](versions/8.1/reports/quality_rereview_ae2.md). 다음 계열은 8순위 Mekanism 계열이었어요.

## 재검수 6순위 · Allthemodium·ATM 광물 · 8.1-stable.15

- [x] Sonnet 워커 1개로 4개 모드 866키 검토, 29키 수정. 오케스트레이터 보정 9키.
- [x] All The Compressed 1,796키를 원래 블록 이름과 규칙 대조, 163키 수정.
- [x] Allthemodium Patchouli 안내서 47필드 직접 검수, 4필드 수정 후 생성 스크립트로 재생성.
- [x] Rod·Gear·광물·차원·바닐라 생물 군계 이름 용어집 기록.
- [x] 재검수·누적 전체 검증, stable.15 ZIP 두 개 생성, 게임 종료 상태에서 9파일 선택 적용.
- [ ] `The Beyond` 표기 결정, 게임 화면 확인.

[재검수 보고](versions/8.1/reports/quality_rereview_atm_ores.md). 다음 계열은 7순위 Applied Energistics 2와 애드온이었어요.

## 재검수 5순위 · 초반 기반 도구·기계·물류 · 8.1-stable.14

- [x] 보류 용어 5개와 1~4순위 불확실 항목 확정, 앞선 계열 62키 반영([결정 보고](versions/8.1/reports/quality_rereview_term_decisions.md)).
- [x] Sonnet 워커 2개로 20개 모드 1,769키 검토, 126키 수정. 1순위 퀘스트 5키 보정.
- [x] 재검수·누적 전체 검증, stable.14 ZIP 두 개 생성, 게임 종료 상태에서 29파일 선택 적용.
- [ ] Building Gadgets 2·Energy Meter 가이드 재검수, 게임 화면 확인.

[재검수 보고](versions/8.1/reports/quality_rereview_early_infra.md). 다음 계열은 6순위 Allthemodium·ATM 광물이었어요.

## 재검수 4순위 · 인벤토리·정보·가이드 UI · 8.1-stable.13

- [x] Sonnet 워커 2개 병렬로 20개 모드 2,443키 검토, 210키 수정(오케스트레이터 보정·추가 9키 포함).
- [x] 바뀐 이름의 퀘스트·다른 모드 사용처 없음 확인, 작업 원본 보정 파일까지 반영.
- [x] 재검수·누적 전체 검증, stable.13 ZIP 두 개 생성, 게임 종료 상태에서 15파일 선택 적용.
- [ ] 보고서의 남은 확인 항목과 게임 화면 확인.

[재검수 보고](versions/8.1/reports/quality_rereview_info_ui.md). 다음 계열은 5순위 초반 기반 도구·기계·물류였어요.

## 재검수 3순위 · Sophisticated 계열 · 8.1-stable.12

- [x] Sonnet 워커 1개로 언어 4개 1,137키 검토, 112키 수정(오케스트레이터 보정 1키 포함).
- [x] Chipped 연동 업그레이드 이름·제한된 통 설정 이름 통일, 이름을 쓰는 퀘스트 없음 확인.
- [x] 재검수·누적 전체 검증, stable.12 ZIP 두 개 생성, 게임 종료 상태에서 선택 적용.
- [ ] Admin(관리자/OP)·Void(제거/공허) 표기 결정, 게임 화면 확인.

[재검수 보고](versions/8.1/reports/quality_rereview_sophisticated.md). 다음 계열은 4순위 인벤토리·정보·가이드 UI였어요.

## 재검수 2순위 2부 · 지도·장신구·웨이스톤·나침반 · 8.1-stable.11

- [x] Opus 오케스트레이터·Sonnet 워커 2개 분업 시험 운영으로 언어 5개 2,644키 검토, 177키 수정.
- [x] 워커 수정 전수 검토, 유지 키 표본 검토, 누락 번역투 8키 보정.
- [x] 재검수·누적 전체 검증, stable.11 ZIP 두 개 생성, 게임 종료 상태에서 6파일 선택 적용.
- [ ] 실제 게임에서 JourneyMap·Waystones·나침반 화면 확인.

[재검수 보고](versions/8.1/reports/quality_rereview_common_ui_2.md)에 분업 평가를 기록해요. 다음 계열은 3순위 Sophisticated였어요.

## 1·2순위 용어 교체 · 8.1-stable.10

- [x] 용어집 6장 기준으로 퀘스트 34키·언어 68키·KubeJS 3줄 교체(141곳 문맥 판단).
- [x] 재검수·누적 전체 검증, stable.10 ZIP 두 개 생성, 게임 종료 상태에서 17파일 선택 적용.
- [ ] `솔라리움`은 Ender IO 계열 재검수 때 아이템 이름과 함께 교체.

[용어 교체 보고](versions/8.1/reports/quality_rereview_term_pass.md)를 참고해요.

## 재검수 2순위 1부 · 공통 UI(JEI·Jade·FTB) · 8.1-stable.9

- [x] 언어 8개 네임스페이스 2,197키를 현재 JAR 영어와 대조, 142키 수정·2,055키 유지.
- [x] 재검수·누적 전체 검증, stable.9 ZIP 두 개 생성, 게임 종료 상태에서 8파일 선택 적용.
- [ ] 2부: JourneyMap·Curios·Waystones·Nature's Compass·Explorer's Compass 검수.
- [ ] 실제 게임에서 JEI·Jade·FTB 설정 화면 확인.

[재검수 보고](versions/8.1/reports/quality_rereview_common_ui.md)를 참고해요.

## 재검수 1순위 · 팩 공통 진행 퀘스트 · 8.1-stable.8

- [x] 퀘스트 19파일 2,023키를 현재 분할 영어와 대조, 575키 수정·1,448키 유지.
- [x] 언어 5개 네임스페이스 67키 검토(3키 수정), KubeJS 6파일 검토(2파일 8줄 수정).
- [x] 모드명 음역·번역체·오역·깨진 문장·서식 코드 위치와 아이템 이름 일치 교정.
- [x] 재검수·누적 전체 검증, stable.8 ZIP 두 개 생성, 게임 종료 상태에서 23파일 선택 적용.
- [ ] 실제 게임에서 메인 퀘스트·2장·3장·건축 팁 화면 확인.

[재검수 보고](versions/8.1/reports/quality_rereview_pack_progress.md)에 수정 유형과 다른 계열로
넘긴 아이템 이름을 기록해요. 다음 계열은 2순위 2부예요.

## Better Advanced Tooltips · 8.1-stable.7

- [x] 현재 2101.1.0-build.5 JAR의 영어 5키·내장 한국어 없음 확인.
- [x] 설정 5키 전체 신규 번역과 키·보호 문자열 검증.
- [x] FTB Quests 1,000파일·66챕터와 KubeJS 871파일 조사; 관련 참조 없음.
- [x] 별도 가이드 없음, 직접 표시 `Fuel:`·오류 안내는 원문 유지로 분류.
- [x] 누적 전체 검증, stable.7 ZIP 두 개 생성, 게임 종료 상태에서 언어 1파일 선택 적용.
- [ ] 실제 게임에서 설정 화면과 툴팁 확인.

[표시 경로 근거](versions/8.1/reports/betteradvancedtooltips_translation.md)와
[완료 보고](docs/archive/reports/8.1/betteradvancedtooltips_completion.md)에 기록해요.
선택된 팩은 stable.1 ZIP이므로 stable.7 팩 활성화와 실제 화면 확인이 필요해요.
다음 대상은 Borderless Window 21키예요.

## Step Crafter · 8.1-stable.6

- [x] 현재 0.1.8 JAR의 영어 79키·내장 한국어 없음 확인.
- [x] 이름·UI·툴팁·설정 79키 전체 번역과 보호 문자열 검증.
- [x] FTB Quests 1,000파일·66챕터와 KubeJS 871파일 조사; 관련 참조 없음.
- [x] 별도 가이드 없음. 제작법 해금용 발전 과제 48파일에 표시 문구 없음 확인.
- [x] 누적 전체 검증, stable.6 ZIP 두 개 생성, 게임 종료 상태에서 언어 1파일 적용.
- [ ] 실제 게임에서 제작기·요청기·관리자·모니터 화면 확인.

언어·표시 경로는 `8a670aa`로 커밋했어요. [완료 보고](docs/archive/reports/8.1/stepcrafter_completion.md)에
배포·적용 근거를 기록해요. 현재 선택된 팩은 stable.1 ZIP이므로 새 stable.6 팩 활성화가 필요해요.
Step Crafter 작업은 여기서 마치며 다음 대상은 Better Advanced Tooltips 5키예요.

## Logistics Networks · 8.1-stable.5

- [x] 현재 JAR 1.13.0의 일반 언어 454키 대조; 내장 한국어 없음.
- [x] 150·150·154개 내부 단위로 이름·UI·필터·툴팁·설정 전체 번역 검수.
- [x] GuideME 17페이지와 가이드 이름·설명 2키, 앵커·등록 컴포넌트 검수.
- [x] FTB Quests 1,000파일·66챕터와 KubeJS 871파일 조사; 관련 참조 없음.
- [x] 전체 누적 검증, stable.5 ZIP 두 개 생성, 종료 상태 확인 후 선택 파일 19개 적용.
- [ ] 실제 게임에서 노드·필터·렌치·컴퓨터 화면과 가이드 확인.

언어 `7aac04a`, 가이드·표시 경로 `6fbd2b1`로 커밋했어요.
[완료 보고](docs/archive/reports/8.1/logisticsnetworks_completion.md)에 적용 경로와 검증 근거를 기록해요.
현재 선택된 번역 팩은 stable.1 ZIP이에요. 새 stable.5 ZIP 활성화 후 화면 확인이 남아 있어요.
Logistics Networks 작업은 당시 여기서 종료했고, 다음 Step Crafter 진행 결과는 위에 기록해요.

## Ad Astra·Giselle Addon · 8.1-stable.4

- [x] 현재 JAR과 일반 언어 831·168키, 내장 한국어 후보 전체 대조.
- [x] 이름·UI·툴팁·발전 과제·소리 자막·마법부여 검수, 언어 단위 커밋 `2e589ee`.
- [x] Astrodux 35파일·165문구, 99페이지의 현재 영어 구조와 보호 문자열 검증.
- [x] 퀘스트 66챕터와 KubeJS 관련 참조 조사, 가이드 단위 커밋 `43b5f70`.
- [x] 누적 전체 JSON 1,800/SNBT 76/JS 27개 문법·기존 파일 보존 검사.
- [x] 누적 ZIP 두 개 검증과 선택 파일 37개 적용 결과 기록.
- [ ] 실제 게임에서 JEI·기계 UI·가이드·애드온 화면 확인.

세부 근거는 [완료 보고](docs/archive/reports/8.1/ad_astra_completion.md)에 기록해요.

## 현재 기준

- [x] 7.1·8.1 보조 코드 제외 안정판 ZIP 네 개 생성·검증.
- [x] 사용자 안정판 정상 작동 확인을 기록. 버전별·화면별 세부 확인은 별도예요.
- [x] 신규 모드·기존 누락·보조 번역 우선순위와 낡은 문서 정리.
- [x] 단축키 이전 방법 안내. 실제 설정 적용은 사용자가 직접 해요.

## 원문 기준 확인 → Auroral 전체

- [x] 현재 설치 목록과 8.1 기준 목록의 차이 및 개인 추가 모드 구분.
- [x] 실행 후 퀘스트와 기준 원문 차이 확인; 수정 대상의 새 원문 검증 기준 확정.
- [x] 새 번역에 맞는 검증·패키징 조건 준비. 과거 해시 검증을 무조건 우회하지 않기.
- [x] Auroral 영어 148키와 현재 한국어 후보·관련 퀘스트·가이드·KubeJS 조사.
- [x] 일반 언어 전체 검수, 퀘스트 제목과 확정 아이템 이름 연결 확인.
- [x] 변경분 문법·보호 문자열·표시 경로 검증 후 계열 커밋.
- [x] 8.1 누적 ZIP 두 개 생성·검증, 배포 문서와 현황 갱신 후 문서 커밋.
- [ ] 사용자 설치 후 해당 모드의 게임 확인 결과 기록.

## Neo Vitae 전체 · 8.1-stable.3

언어 3,053키와 직접 표시 문구 61키, 퀘스트 105키 검수를 마쳤어요.
세부 수치와 원문 차이는 [완료 보고](docs/archive/reports/8.1/neovitae_completion.md)에 있어요.

- [x] 현재 JAR 영어 3,053키·한국어 후보 유무와 가이드·퀘스트 조사.
- [x] 일반 이름·UI·툴팁·가이드 언어 전체 검수와 용어 통일.
- [x] 관련 퀘스트 제목·Task·자동 제목을 확정 아이템 이름과 대조.
- [x] 문법·보호 문자열·가이드 표시 경로 검증 후 계열 커밋.
- [x] 다음 누적 ZIP 두 개 생성·검증과 배포 문서·현황 갱신.
- [ ] 사용자 설치 후 해당 모드의 게임 확인 결과 기록.

원문 기준의 상세 근거는 [단계 0 보완 보고](docs/archive/reports/8.1/stage1_source_baseline.md)에 있어요.
사용자 설치 후 화면 확인은 파일·정적 검증과 구분해 대기 항목으로 남겨요.
단계 1 당시에는 실제 인스턴스를 수정하지 않았어요. 이번 적용은 현재 `AGENTS.md`를 따르며,
7.1 안정판과 보조 코드 제외 방침을 유지해요.
