# 품질 재검수 15순위 · 전력(Powah·Flux Networks·Extreme Reactors·Ender IO)

기준 커밋 `9691905`의 8.1 산출물을 현재 JAR 영어 원문과 키 단위로 다시 대조했어요. 배포 번호는 올리지 않았어요.
언어·퀘스트·Powah 가이드는 워커 초안을 오케스트레이터가 검토·보정했고, Extreme Reactors 안내서는 워커가 새로
검수한 뒤 오케스트레이터가 고친 곳을 모두 읽었어요.

## 범위와 결과

| 대상 | 검토 | 수정 | 유지 |
|---|---:|---:|---:|
| 언어 `enderio` | 605키 | 51 | 554 |
| 언어 `bigreactors` | 522키 | 45 | 477 |
| 언어 `powah`·`lollipop`·`fluxnetworks`·`zerocore` | 413키 | 8 | 405 |
| 퀘스트 `powah`, `extreme_reactors` | 110키 | 18 | 92 |
| 가이드 Powah·Extreme Reactors | 121파일 | 40파일 80곳 | 81파일 |

이름이 바뀌면서 다른 계열 4곳도 맞췄어요: Productive Bees 벌 2종과 퀘스트 제목 2개, allthecompressed
`활기찬 합금 블록` 9키(용어 되돌림 뒤 원래 값), `achapter_2r_6the_atm_star` 퀘스트 1개, `apotheosis_2` 퀘스트 1개.
KubeJS 표시 문구는 없어요. 수정본은 `working/quality_rereview/power/`에 있어요.

## 주요 수정 유형

- 확정 용어: `솔라리움`→`소울라리움`, `스포너`→`몬스터 생성기`(Ender IO), `감압판`→`압력판`
  (바닐라 `경형·중형 무게 압력판`), `가공 전 옐로륨`→`옐로륨 원석`, `막대`→`막대기`(바닐라 `막대기`와 통일).
- Extreme Reactors UI: 신호 동사를 `방출`로, `블레이드`→`날개`, `조합법`→`제작법`, `승수`→`배율`,
  멀티블록 오류 문장 `~에 유효하지 않습니다`→`~에 사용할 수 없습니다`.
- 안내서: 영어로 남아 있던 부품 사용 안내 약 30곳과 제작법 제목 약 30곳을 번역하고, 라벨을
  `필수 여부 / 설치 가능 위치 / 종류 / 화면`으로 통일했어요. `Forge 충전 포트`는 아이템 이름 `FE 충전 포트`로 맞췄어요.
- 퀘스트: `Passive Power`를 `수동 발전`(손으로 하는 발전처럼 읽힘)에서 `패시브 발전`으로, `Task Screen`을
  `과제 화면`으로, 번역투 문장 정리. 책 이름 `The Extreme Book`은 게임에서 번역되지 않으므로 퀘스트도 영어 이름을 따랐어요.
- 말투: 워커 초안이 발전 과제 농담 3개를 `~습니까?`로 바꿨지만, 해요체 지침에 맞게 원래 표현을 유지했어요.

## Vibrant 표기 되돌림

용어집에서 미리 정한 `생동`(`생동 축전기 뱅크` 등)이 낯설어 뜻이 전해지지 않는다는 사용자 판단에 따라
`활기찬`으로 되돌렸어요. Ender IO 13키, allthecompressed 9키, Mystical Agriculture 작물 1키, Productive Bees 벌과
퀘스트 제목이 대상이에요. Grains of Vibrancy는 원래 표기 `활력의 알갱이`예요.

## 검증과 적용

- `quality_rereview_lang.py`·`quality_rereview_quests.py`·`quality_rereview_guides.py` 오류 0(전력과 연결된 4개 계열 포함).
- `verify_quality_rereview.py` 통과, 번역투 패턴 검사 0건, 유지 키 무작위 45개 확인.
- 게임을 끈 상태에서 52파일을 선택 적용했고 계획 밖 변경은 없어요. 표시 경로 감사 4개 갱신 뒤
  `verify_stable_release.py --version 8.1 --no-write` 통과.

## 분업 평가

| 항목 | 결과 |
|---|---|
| 워커 | 언어·퀘스트 초안 3명(이전 세션), Extreme Reactors 안내서 1명 |
| 되돌림 | 3키(농담 말투) |
| 보정 | 퀘스트 3키(번역투 2, 책 이름 1), 안내서 라벨 3곳 |

## 남은 확인 항목

- 실제 게임 화면은 미확인이에요.
- 예전 생성용 작업 파일(`working/enderio/quest_overrides.json`, `working/apotheosis/quest_overrides.json` 등)에는
  옛 이름이 남아 있어요. 현재 산출물은 재검수 수정본으로 만들어져 영향은 없지만, 그 파일로 다시 생성하면 되살아나요.
- 다른 모드의 `감압판`, `~ 스포너`(각 모드 고유 이름)는 해당 계열을 검수할 때 판단해요.
