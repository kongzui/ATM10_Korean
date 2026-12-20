# 품질 재검수 10~12순위 · Apotheosis, Artifacts·Relics, Refined Storage

기준 커밋 `9691905`의 8.1 산출물을 현재 JAR 영어 원문과 키 단위로 다시 대조했어요. 배포 번호는 올리지 않았어요.
사용자가 게임 화면을 확인한 뒤 8.1-stable.21에 넣을지 정해요. Sonnet 워커가 수정본을 만들고 오케스트레이터가
고친 키를 전부 검토했어요.

## 범위와 결과

| 순위 | 대상 | 검토 | 수정 | 유지 |
|---:|---|---:|---:|---:|
| 10 | Apotheosis 계열·Gateways 언어 5개 | 1,547키 | 154 | 1,393 |
| 10 | 퀘스트 `apotheosis_2`·`apotheosis_gear`·`apothic_enchanting` | 267키 | 92 | 175 |
| 10 | Patchouli 가이드 Apothic Chronicle | 126파일 | 21파일 69곳 | 105파일 |
| 11 | Artifacts·Relics·Reliquified Artifacts 언어 3개 | 1,568키 | 556 | 1,012 |
| 11 | 퀘스트 `artifacts`·`relics` | 234키 | 37 | 197 |
| 12 | Refined Storage 계열 언어 12개 | 1,490키 | 82 | 1,408 |
| 12 | 퀘스트 `refined_storage` | 126키 | 6 | 120 |

세 계열에 KubeJS 표시 문구는 없어요. 수정본은 `working/quality_rereview/{apotheosis,artifacts_relics,refined_storage}/`에
있어요.

## 주요 수정 유형

- Apotheosis: Apothic Spawners의 `스포너`→바닐라 이름 `몬스터 생성기`(룬·사슬·개조·가이드 포함),
  `에테르나`·`콴타`·`비전`→`이터나`·`퀀타`·`아르카나`, `제조법`→`제작법`, 동작 `생성`→`스폰`, `스폰 알`→`생성 알`.
- Relics: 긴 이름 `유물 소지자`→`착용자`, `재사용 대기시간`→`쿨타임`, `은신`(Sneak)→`웅크리기`,
  `발사체`→`투사체`, `경험치 구체`→바닐라 이름 `경험 구슬`.
- Relics 통계·경험치 문구: `대상이 시들었다`→`시들게 한 대상`, `기아 회복`→`회복한 허기`,
  `경험치가 +1됩니다`·`+1을 얻습니다`→`경험치 +1`처럼 같은 종류의 문구를 한 형식으로 맞췄어요.
- Refined Storage: 조사 오류(`반입기이`), `차원간`→`차원 간`, 유체 용량 `16384b`→`16384B`, Step Crafter 해요체,
  `석탄 정수`→`석탄 에센스`.
- 퀘스트 말투: 기능·조건을 알려 주는 문장은 합쇼체로 통일하고, 농담·혼잣말·감탄과 인용 대사는 해요체로 뒀어요.
  처음에는 농담까지 합쇼체로 바꿨다가 사용자 의견에 따라 44키 51문장을 해요체로 되돌렸어요
  (`깜빡했습니다...`→`깜빡했네요...`). `화염 저항을 챙겨 왔기를 바랍니다... 안 챙겼다고요? 행운을 빌어요.`도 이때 다듬었어요.

## 다른 모드 이름과 맞춘 방식

`apotheosis_2` 퀘스트는 다른 모드의 블록도 소개해요. Ender IO, Draconic Evolution과 Mob Grinding Utils는 아직
재검수하지 않았으므로 현재 언어 파일의 이름(`동력 스포너`, `부서진 스포너`, `안정화된 스포너`, `엔티티 스포너`)을
그대로 썼어요. 15·17순위에서 이 이름을 `몬스터 생성기`로 바꾸면 아래 두 퀘스트도 같이 바꿔야 해요.

- `quest.263860CADB3D76C6.quest_desc`(Ender IO)
- `quest.52FAF122466FDDC9.quest_desc`(Draconic Evolution)

## 검증과 적용

- 계열별 `quality_rereview_lang.py`·`quality_rereview_quests.py`·`quality_rereview_guides.py` 오류 0.
- `verify_quality_rereview.py` 통과(재검수한 전체 계열).
- `verify_stable_release.py --version 8.1 --no-write`는 게임이 켜져 있어 통과로 끝나지 않았어요. 검증하는 동안 게임이
  월드·로그·지도 캐시를 저장해 `검증 중 실제 인스턴스가 바뀌었다`는 오류가 나요. 이 비교만 빼고 같은 검사를 임시로
  실행하면 오류 0으로 통과해요. 게임을 끈 뒤 원래 명령으로 다시 확인해야 해요.
- 이 과정에서 가려져 있던 문제 두 개를 찾아 고쳤어요. 게임 실행 때 퀘스트 파일이 합쳐져 어긋난 표시 경로 감사 4개를
  `refresh_route_audits.py`로 갱신했고, Step Crafter 검수 기록 `review.json`의 31키를 새 번역과 맞췄어요.
- 바꾼 Python 파일 3개는 `ruff format --check`·`ruff check` 통과.
- 게임 적용은 보류했어요. Java 프로세스 2개가 실행 중이었어요. 적용할 파일은 41개(언어 14, 퀘스트 6, 가이드 21)예요.

## 남은 확인 항목

- 실제 게임 화면은 모두 미확인이에요.
- `quest.6904EC449FBEE387.quest_desc`(Refined Storage)는 줄바꿈 표기가 원문과 달라 게임에서 줄이 잘 나뉘는지 봐야 해요.
- `artifacts.config.items.snorkel.isInfinite.description`은 영어 설명이 키 이름과 반대라서 키 뜻에 맞춘 번역을 유지했어요.
- 원문에 `%1$s%`처럼 `%`가 하나뿐인 문구(Charm of Sinking)는 원문과 똑같이 뒀어요.
