# 품질 재검수 6순위 재점검 · Allthemodium·ATM 광물

8.1-stable.15에서 끝낸 6순위를 기준 커밋 `b9c503db`의 산출물로 다시 검수했어요. 배포 번호는 올리지 않았어요. 지난 기록은
[이전 보고](quality_rereview_atm_ores.md)에 있어요.

Sonnet 워커 하나가 압축 블록을 뺀 866키를 읽었고, 오케스트레이터는 같은 866키를 원문과 나란히 훑은 뒤 워커가 고친 90키를 전부
확인했어요. 압축 블록은 프로그램으로 대조하고 안내서와 퀘스트 이름은 직접 봤어요.

## 범위와 결과

| 대상 | 검토 | 수정 | 유지 | 방식 |
|---|---:|---:|---:|---|
| `allthemodium` | 306 | 3 | 303 | 워커 |
| `allthearcanistgear` | 28 | 2 | 26 | 워커 |
| `allthewizardgear` | 16 | 0 | 16 | 워커 |
| `alltheores` | 516 | 85 | 431 | 워커 |
| `allthecompressed` | 1,796 | 0 | 1,796 | 규칙 검사 |
| 언어 합계 | 2,662 | 90 | 2,572 | |
| Allthemodium 안내서 | 47필드 | 3 | 44 | 직접 검수 |
| 퀘스트 `allthemodium` 이름 맞춤 | - | 5 | - | 직접 검수 |
| 퀘스트 `ice__fire` 차원·생물 군계 이름 | - | 17 | - | 직접 검수 |

모드 내장 한국어와 값이 같던 키는 All The Ores 292개, All The Compressed 819개였고 고칠 곳이 없었어요. `ice__fire` 챕터의
편집용 저작권 안내문 1개는 반영 도구가 다른 챕터와 같은 문구로 바꿨어요.

수정본은 `working/quality_rereview/atm_ores_2/`에 있어요. 겹치는 퀘스트 3키는 `pack_progress`와 `pack_progress_2`도 새 값으로 맞췄어요.

## 압축 블록 대조

기본 이름 199개의 9단계 표기가 모두 같은지, 원래 블록의 지금 이름과 같은지 바닐라 공식 한국어와 블록 ID로 확인했어요.

- 9단계 표기 불일치 0개, 원래 블록 이름과 일치 174개.
- `부서진 엔드 돌`은 Occultism 쪽 `부셔진`이 맞춤법 오류라 유지했어요. `눈 블록`은 바닐라 이름과 같아요.
- 원래 블록이 지금 팩에 없거나 다른 이름을 쓰는 23개는 직접 읽었고 고칠 곳이 없었어요.
- 2~5순위와 7·8순위 재점검에서 바뀐 이름 때문에 어긋난 압축 블록은 없어요.

## 주요 수정 유형

- 차원 이름 오역(Ice and Fire 퀘스트): 차원 The Other를 `다른 숲`, `다른 사막`, `다른 것`, `다른 묘지`로 옮긴 문장을 `디 아더`로 고쳤어요.
  생물 군계 이름도 게임 속 이름인 `디 아더: 사막`, `디 아더: 영혼 모래 골짜기`, `고대 뒤틀린 숲`, `고대 진홍빛 숲`으로 맞췄어요.
- 차원 이름 짝 맞추기: `The Beyond`만 영어로 남아 있어 `디 아더`처럼 `디 비욘드`로 바꿨어요(언어 2키, 퀘스트 5키).
- 겹말: All The Ores 광석 설명 85개 `Y -64~Y 320 사이에서 발견`→`Y -64~Y 320에서 발견`.
- 이름: `Allthemodium 합금 칼날`→`Allthemodium 합금 검`(아이템 ID가 `alloy_sword`인 검).
- Ars Nouveau 화면과 맞춤: `%s의 실타래`→`%s 실타래`, 진실의 시야 설명의 `1단계~4단계`→`1티어~4티어`.
- 안내서: Discord의 `도움말`→`도움을 청하거나`(For help의 오역), `방어구 선택지에 관한 정보`→`방어구에 관한 정보`.

## 이름 결정

| 원문 | 기존 | 수정 | 근거 |
|---|---|---|---|
| The Beyond | The Beyond | 디 비욘드 | 같은 모드의 The Other가 `디 아더`. 텔레포트 패드 이동 대상에 두 이름이 함께 나옴 |
| Allthemodium Alloy Blade | Allthemodium 합금 칼날 | Allthemodium 합금 검 | 검 아이템. Aether·Ice and Fire 등 다른 모드의 Blade 무기도 `~검` |
| Thread of ~ (All The Arcanist Gear) | ~의 실타래 | ~ 실타래 | Ars Nouveau의 실타래 이름 형식 |

고치지 않고 남긴 것이에요.

- `allthemodium_source_jar`의 영어는 `Unobtainium Source Jar`지만 원문 오류라 `Allthemodium 마나 단지`를 유지했어요.
- 텔레포트 패드 설명 `채굴 차원 및 기타 장소`(Mining Dimension, and Other places): Other가 디 아더를 가리키는 말장난일 수 있지만 `다른 곳`으로도
  읽혀 유지했어요.
- Spell Book은 원래 모드를 따라 Ars Nouveau 쪽 `마도서`, Iron's Spells 쪽 `주문서`로 다르게 둬요.
- `ice__fire` 챕터의 나머지 문장은 번역투가 많아요. 23순위 Ice and Fire에서 전체를 검수해요.

## 분업 운영 기록

| 항목 | 결과 |
|---|---|
| 워커 | Sonnet 1개, 약 14.2만 토큰, 약 1분 20초 |
| 워커 수정 | 90키, 형식 오류 0, 모두 그대로 채택 |
| 오케스트레이터 추가 | 안내서 3필드, 퀘스트 22키 |

## 검증과 적용

- 언어·퀘스트 반영 도구 오류 0, `verify_atmgear_guide.py`, `verify_quality_rereview.py`, `verify_stable_release.py --version 8.1 --no-write` 통과.
  게임 적용 뒤에도 다시 돌렸어요.
- 게임이 꺼진 상태에서 언어 3파일, 안내서 3파일, 퀘스트 2파일을 선택 적용했어요. 계획 밖 변경은 없고 저장소와 게임 파일이 바이트까지
  같아요. 원래 파일은 `temp/backups/20261222_160145_204500/`에 있어요.
- 게임 화면은 직접 보지 못했어요. 텔레포트 패드에 나오는 `디 비욘드`와 Ice and Fire 퀘스트는 화면 확인이 필요해요.
