# 번역 누락 보충 보고서

작업일: 2026-12-22. 기준 커밋: `643d341e`. 대상: ATM10 8.1.

품질 재검수를 잠시 멈추고, 한국어가 아예 없던 부분을 팩 전체에서 찾아 채웠어요. 문체와 이름은 재검수와 같은
규칙(`AGENTS.md`, 용어집)을 따랐어요.

## 1. 조사

- 모드 JAR과 그 안에 묶인 JAR의 영어 언어 파일 409개 네임스페이스를 현재 산출물과 키 단위로 대조했어요.
  영어로 남던 키가 5,005개, JAR에만 한국어가 있고 프로젝트가 검수하지 않은 키가 812개였어요.
- 안내서는 GuideME, Patchouli, Oracle Index, 괴물 도감을 모두 봤어요. 한국어 책이 없던 묶음이 8개였어요.
- FTB Quests에는 빠진 문장이 없었어요. KubeJS와 데이터팩에서는 영어 이름 5개를 찾았어요.

## 2. 번역한 것

| 영역 | 분량 | 내용 |
|---|---:|---|
| 화면·아이템 문구 | 5,645키 | 언어 파일 141개 네임스페이스. 한국어 파일이 없던 네임스페이스가 117개 |
| 기존 값 고침 | 86키 | MFFS 화면 문구 76, 주방 모서리 색 이름 6, 영어로 남거나 비어 있던 값 4 |
| 안내서 | 1,071문장(195파일) | 아래 표 |
| KubeJS·데이터팩 | 4파일 | 투명 아이템 액자 2개, Apotheosis 정예 몹 이름 3개 |
| 퀘스트 | 3키 | 새 이름에 맞춰 `라벨 접근기`, `메가 횃불`, `벌 대백과`로 통일 |

5,645키 가운데 4,911키는 화면에 영어로 나오던 문구예요. JAR에 한국어가 있던 734키는 영어와 대조해 231개는 그대로 쓰고 나머지는 고쳤어요.

| 안내서 | 문장 |
|---|---:|
| Ice and Fire 괴물 도감 | 307 |
| MFFS 위키(Oracle Index) | 268 |
| Little Big Redstone 가이드 | 225 |
| Iron's Spells 안내서 | 93 |
| Extended Industrialization 가이드 | 73 |
| Energy Meter 가이드 | 56 |
| XNet(기술 가이드 안의 XNet 분류) | 33 |
| Industrialization Overdrive 가이드 | 16 |

- 분량이 큰 모드: Dyenamics and Friends 1,944키(색깔 변형), Bookshelf 208, Accessories 178, Storage Delight 178,
  ModernFix 155, Shiny! 137, Moonlight 136, No Chat Reports 129, Utilitarian 111, NotEnoughAnimations 107.
- Patchouli 책 이름과 첫 화면 문구는 모드가 문구 자체를 번역 키로 쓰므로 언어 파일에 등록했어요. 예전에
  `kubejs/data/`에 넣은 `book.json`은 Patchouli가 모드 JAR만 읽어 효과가 없을 수 있어, 같은 번역을 언어 파일에도 넣었어요.
- MFFS는 새 위키의 용어와 화면 문구가 맞지 않아 기존 화면 문구도 함께 고쳤어요(`진상`→`권한`, `달리기`→`작동 중`).

## 3. 일부러 남긴 영어

- 공식 모드명, 키보드 키, 단위, 알고리즘 이름처럼 원문이 나은 101키는 `working/missing_translation/keep_english.json`에
  이유와 함께 적었어요.
- 플레이어에게 보이지 않는 자료는 번역하지 않았어요: Modonomicon 예제 책 137키, Patchouli 시험 책 13키, `comment_id` 2키,
  Mekanism의 ComputerCraft 함수 설명, Ender IO의 시험용 책, Productive Trees의 상점 설정 이름.
- Tombstone의 산호 성가 두루마리 20편은 모드가 JAR 안의 영어 파일만 읽어서 리소스팩으로 바꿀 수 없어요.
- Forbidden Arcanus의 연구 화면 문구 6개는 연구 책상에 이름조차 없는 미완성 기능이라 남겼어요.
- CC: Tweaked의 `glasses_modules` 도움말 1개는 남겼어요.

## 4. 검증과 적용

- `scripts/missing_languages.py`: 141개 네임스페이스의 누락·자리표시자·서식·자료형 오류 0.
- `scripts/missing_guides.py`: 8묶음 1,071문장의 태그·링크·숫자·줄 수 오류 0.
- 누적 검증기에 `working/quality_rereview/missing_translation/scope.json`으로 등록했어요. 새 안내서는 현재 JAR과 번역으로
  다시 만든 내용과 같은지, 처음 덮어쓰는 KubeJS 파일은 적어 둔 이름만 바뀌었는지 확인하는 검사를 더했어요.
- 재검수 누적 검증, 안정판 검증, 진단 모두 통과했어요.
- 게임이 꺼진 상태에서 343파일을 적용했고, 예상 밖 변경 없이 저장소와 게임 파일이 바이트까지 같아요.
- 게임 화면은 직접 확인하지 않았어요. 8.1-stable.23으로 배포했어요.

## 5. 게임에서 확인할 곳

- Ice and Fire 괴물 도감: 글이 그림과 겹치거나 줄이 넘치지 않는지.
- Energy Meter 가이드의 `interface.md` 안쪽 링크: 제목이 한국어라 해당 문단으로 바로 이동하지 않을 수 있어요.
- 가이드 책 이름(`벌 대백과`, `나무 대백과`, `왕초보를 위한 장치 안내서`, `LaserIO 입문`).

## 6. 다른 순위로 넘긴 것

- Mahou Tsukai는 도움말과 설명 전반이 기계 번역 수준이에요. 이번에는 영어로 남은 1키만 고쳤어요.
- `Light Gray`를 `밝은 회색`(Railcraft 8, Little Big Redstone 4 등 20개)이나 `연한 회색`(Ender IO 6개)으로 옮긴 이름이 남아 있어요.
  바닐라 표기는 `회백색`이에요.
