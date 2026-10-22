# 사용자 제보 수정 · 8.1-stable.19

2026-10-21~22 배포 댓글로 받은 제보 세 건을 현재 8.1 산출물과 원본에서 확인하고 고쳤어요.
기준 커밋은 `27135c5`(stable.18)예요.

## 1. 네더 시련의 금고가 열리지 않음

- 원인: Hellish Trials 구조물 번역에서 금고 설정(`config.key_item`)의 열쇠 이름을
  `네더 시련 열쇠`로 바꿨지만, 열쇠를 주는 시련 생성기 전리품은 영어 이름 `Nether Trial Key`
  그대로였어요. 바닐라 금고는 열쇠의 이름까지 같아야 열리므로 둘이 어긋나 열 수 없었어요.
  불길한 금고(`Nether Trial Ominous Key`)도 같은 문제였어요.
- 수정: 열쇠 전리품 2개(`spawners/nether_trial/nether_trial_normal.json`, `..._ominous.json`)를
  `overrides/kubejs/data/`에 추가하고 `set_name`의 표시 문자만 금고와 같은 한국어로 바꿨어요.
  나머지 내용은 JAR 원본과 같아요. Dungeons Arise처럼 금고와 열쇠를 함께 번역하는 방식이에요.
- 재발 방지: `scripts/gateways_hellish_family.py`가 금고 번역표에서 열쇠 이름을 가져와
  전리품을 만들고, 검증에서 금고가 요구하는 이름과 전리품 열쇠 이름이 같은지 확인해요.
- 비슷한 문제 점검: 산출물이 바꾼 모든 금고 구조물(Dungeons Arise 8개, Hellish Trials 2개)의
  열쇠 이름·구성 요소를 실제로 적용되는 전리품(산출물 > 인스턴스 KubeJS > JAR)과 대조했어요.
  Dungeons Arise는 모두 일치했고, 불일치는 Hellish Trials 2개뿐이었어요.
- 남는 점: 이미 영어 이름으로 받아 둔 열쇠는 한국어 금고에 맞지 않아요. 이 리소스팩을
  적용하기 전에 생성된 영어 금고는 새 한국어 열쇠로 열리지 않아요. 이런 경우는 명령어로 열쇠
  이름을 바꿔야 해요.

## 2. 퀘스트의 `&` 표기 오류

FTB Quests 언어 파일에서 글자 `&`는 파일에 `\\&`로 적어야 해요. 그대로 `&`를 쓰면 서식 코드로
읽혀 오류가 나고, `\\\\\\&`처럼 역슬래시가 겹치면 화면에 `\&`가 보여요.

- 전체 분할 퀘스트 파일을 검사해 제보 목록과 같은 13키를 찾았고 모두 고쳤어요(서식 코드 `&z`와
  영어 원문의 URL `&t=`는 원문과 같아 정상).
- 재발 방지: `scripts/build_ae2_quests.py`의 `validate_value`에 `& 이스케이프 오류` 검사를 더했어요.
  원문에 없는 맨 `&`나 겹친 역슬래시가 있으면 퀘스트 반영·누적 검증이 실패해요. 수정 전 산출물에
  적용하면 정확히 이 13키만 잡혀요.

## 3. `Forbidden & Arcanus` 이름

공식 모드명 규칙에 따라 `포비든 \& 아르카누스`(`quest.66FE4552E09B5EFF`)와
`포비든 앤 아카누스`(`quest.230EEE4671B46D0C`)를 `Forbidden \& Arcanus`로 고쳤어요.
산출물 퀘스트에 남은 음역은 없어요(Productive Bees의 `아르카누스 벌`은 벌 이름이라 유지).

## 고친 퀘스트 키

| 파일 | 키 | 내용 |
|---|---|---|
| forbidden__arcanus | 092BB595F75D5536.title, 07BEE6FEC14765DC, 092BB595F75D5536, 185DBBDD252CBA0C, 29434DB0CC2E30E6, 356102D5B5F3CA1E, 3B5DEB942752B3BF, 6BA2BC09E23B34A9 | `&` 표기 |
| forbidden__arcanus | 66FE4552E09B5EFF, 230EEE4671B46D0C | `&` 표기·모드명 |
| twilight_forest | 01748C2CD9C97523.title, 7B4A687EB505C2FF.title | `&` 표기 |
| industrial_foregoing | 0E8647B8EB4AAC41.title | `&` 표기 |
| allthemodium | 7CC96CE9901F25BB | `&` 표기 |
| industrial_foregoing | 2F69010E1FA2787D | 숨김 라이선스 퀘스트를 표준 문구로(검수 도구 규칙) |

고치는 김에 같은 문단의 명백한 오류도 바로잡았어요: `재료이`, `대장간&r는`, `이(가)`, 조사 앞 공백,
`아닐 겁니다 일이에요`, `엘리멘타리움`→`엘레멘타리움`(아이템 이름), `Y 단계`→`Y 레벨`,
3B5DEB의 밑줄 서식이 모드명에 붙던 순서. Forbidden & Arcanus 퀘스트 나머지 문장은 이번 범위가
아니며 이후 계열 재검수에서 다뤄요.

## 4. Modern UI 안내

Modern UI와 AE2 가이드를 한국어와 함께 쓰면 가이드의 글자 너비가 잘못 계산되어 글자가 겹친다는
제보예요. 리소스팩 문제가 아니라 글꼴 렌더링 호환 문제라 파일은 고치지 않고 배포 안내와 README에
주의 사항으로 적었어요. 직접 재현하지는 않았어요.

## 검증

- `quality_rereview_quests.py user_feedback`: 467키, 수정 15, 오류 0
- `verify_quality_rereview.py`, `verify_stable_release.py --version 8.1`: 통과
- 금고 열쇠 대조: 금고 10개 모두 일치
- 게임 화면 확인은 하지 않았어요.
