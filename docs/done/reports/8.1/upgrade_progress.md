# ATM10 8.1 번역 업그레이드 진행 현황

기준일: 2026-09-09. 원문·키 수는 이전 호환판 감사 기록을 유지해요.

## 배포 방식

현재 배포는 Auroral·Neo Vitae·Ad Astra·Logistics Networks·Step Crafter 번역을 더하고
보조 번역 실행 코드를 제외한 `8.1-stable.6`과 `7.1-stable.1`이에요.
일반 언어·퀘스트·가이드·ATM10 원래 스크립트 번역은 유지해요. 프로젝트가 추가한 보조 파일
네 개는 주석만 있는 파일로 교체해 기존 설치의 실행 코드를 비활성화해요.
보조 제외 범위는 `docs/AUXILIARY_TRANSLATION_SCRIPTS.md`, 최초 안정판 근거는
`stable_release.md`, 현재 추가 범위는 `ad_astra_completion.md`를 확인해요.
에이전트는 이번 안정판을 실제 인스턴스에 적용하지 않았어요. 사용자가 직접 설치한 뒤
정상 작동을 확인했어요. 버전별·화면별 확인 목록은 없으며 전체 기능 검증으로 확대하지 않아요.

## 완료한 범위

- 버전별 산출물 분리, 8.1 원문 조사, FTB Quests 분할 언어 이식과 KubeJS 갱신
- 기존 MI, Sophisticated, Apotheosis, Ars Nouveau, Iron's Spells, SecurityCraft,
  CC:Tweaked, Mekanism, Herbs and Harvest, MineColonies, Waystones, EnderDrives,
  클라이언트 UI, JEI, Create, Eternal Starlight, FTB Teams, Supplementaries·Amendments 작업 유지
- 기존 모드 신규·변경분 누락 111키 번역 및 기존 값 10키 교정
- 가이드 JSON 2개 중복 닫기 제거, 빌드·검증기 재발 방지, Modern UI 전용 글꼴 제외
- Cataclysm·Relics 챕터의 낡은 구조 수정 및 챕터 6개 현재 원본 구조 대조
- PneumaticCraft 가이드의 경험치 흡수·차원 이동·새 차원 조건 위젯 반영
- 리소스팩 메타데이터를 8.1로 갱신하고 설치 가능한 ZIP 패키징 도구 추가

## 유지한 번역과 이전 원문 검증 수치

- 모드 언어 파일 286개, 전체 값 147,388개
- 7.1과 값이 같은 재사용 항목 145,208개. 이번에 새로 번역한 수가 아니라 누적 재사용 수예요.
- 기존 모드의 현재 신규·변경 영어 키 중 번역 누락 0개, 기존 유효 번역 키 손실 0개
- JSON·메타데이터 1,761개, SNBT 76개, JavaScript 27개 문법 검사 통과
- 자리표시자·서식·줄바꿈 오류 0개, Tempad 특수 텍스트 컴포넌트 10개 구조 확인
- 리소스·가이드·데이터 출처 검토 2,274개, 퀘스트 구조 6개·작물/등급 설정 13개 대조
- FTB Quests 번역 8,858키, 의도적 자동 제목 생략 64키 유지
- 글꼴 참조 3개 정상, 현재 사용하는 TTF의 한글 음절 11,172자 포함 확인

초기 보호 문자열 경고 69건 중 67건은 강조 문구 또는 `%%`와 순번 자리표시자 순서에 대한
검사 오탐이었어요. 실제 내용·줄바꿈 변경 2건은 번역을 수정했고, 오탐은 범위를 좁혀
검증기를 보완했어요. 숫자 자리표시자와 비순번 인자 순서는 계속 검사해요.

## 후속 업데이트

- 신규 11개 네임스페이스 후보, 4,779키: Neo Vitae, Ad Astra와 애드온, Logistics Network,
  Auroral, Step Crafter, Borderless, Better Advanced Tooltips, Moog's Structures,
  Common Storage Lib, Invasive Optimizations
- 기존 산출물부터 없던 영어 키 2,120개: 버전업 누락과 구분하며, 현재 모드 자체 번역이나
  다른 네임스페이스를 통한 표시를 먼저 확인해요.
- 기존 감사 밖의 별도 output 없는 98개 네임스페이스를 `additional_namespace_backlog.md`에
  추가 조사 후보로 정리했어요. 내장 번역·다른 표시 경로를 확인하기 전 미번역으로 확정하지 않아요.
- 퀘스트 제목 감사는 작업 전 1,210개, 실제 적용 후 1,098개 후보를 반환해요. 정상적인 자동
  아이템명, 공식 모드명·저작권 표기와 기존 이름 불일치가 섞여 있어 실제 오류 수가 아니에요.
  전체 번역 품질 개선을 호환판의 새 번역 누락과 혼동하지 않아요.
- 이전 수정판에서 EnderDrives Java 문자열 처리 오류가 추가로 확인돼 보조 실행 코드를 제외했어요.
  사용자가 안정판 정상 작동을 확인했으며, 각 모드·화면의 세부 검수는 후속 작업에서 기록해요.

현재 작업 순서는 [누적 업데이트 로드맵](../../plans/ATM10_VERSION_TRANSLATION_UPGRADE_PLAN.md),
모드별 후보 수는 [번역 현황](../../plans/MOD_TRANSLATION_PLAN.md)을 확인해요.
현재 배포 근거는 `stable_release.md`, 자동 검증은 `stable_validation.json`, ZIP 목록은
`../manifests/8.1-stable.1_packages.json`이에요. `compat_*`는 이전 배포의 이력이에요.
현재 실행 후 원문과의 대조 실패 기록은 `current_instance_compat_audit.json`에 남아 있으며,
다음 번역 변경 시 새 원문 검증을 해야 해요. 사용자 정상 작동 확인으로 이 기록을 지우지 않아요.

## 2026-09-13 · Auroral 누적 stable.2

- 일반 언어 148키: 신규 한국어 146, 공식 이름 유지 2, 기존 일반 언어 재사용 0.
- GuideME 29페이지 번역, 현재 JAR의 한국어 리소스 탐색 경로 확인.
- 기존 퀘스트 46키 검수: 용어·제목 수정 34, 그대로 재사용 12. 관련 KubeJS 표시 문구 추가 없음.
- 현재 원문·검수 기록·보호 문자열 대조 및 전체 JSON 1,762/SNBT 76/JS 27개 문법 검사 통과.
- 기존 2,633파일 해시 보존, 실제 인스턴스 변경 없음. ZIP 루트·CRC·파일 내용 검사 통과.
- 보고서: `8.1-stable.2_stable_validation.json`; ZIP 목록: `../manifests/8.1-stable.2_packages.json`.
- 사용자가 ZIP을 설치해요. 새 게임 화면 확인은 대기 중이며 Neo Vitae는 다음 누적 배포로 진행해요.

## 2026-09-13 · Neo Vitae 누적 stable.3 · 이번 작업 종료

- 현재 JAR 영어 3,053키 검수: 새 한국어 2,953키, 고유명사·단위 유지 100키.
- 책의 직접 문구 61키 추가: 한국어 49키, 이름 유지 12키. 최종 언어 파일 3,114키.
- 책 JSON 223개와 참조 언어 1,529키, 직접 문자열의 현재 Modonomicon 처리 경로 검증.
- 기존 퀘스트 105키 중 66키의 용어·제목 수정, 39키 재사용. 구조와 진행 조건 유지.
- KubeJS 추가 표시 문구 변경 없음. 보조 번역 실행 코드와 7.1 산출물은 이전 상태 유지.
- 전체 문법·보호 문자열·현재 원문·범위·ZIP 무결성 검사와 Python Ruff 검사 통과.
- 보고서: `8.1-stable.3_stable_validation.json`; ZIP 목록: `../manifests/8.1-stable.3_packages.json`.
- [Neo Vitae 완료 보고](neovitae_completion.md)에 원문 설명 차이와 처리 근거 기록.
- 실제 인스턴스에 적용하지 않았어요. 새 번역의 게임 화면 확인은 사용자 설치 후 진행해요.
- 사용자의 이번 작업 단위까지만 완료하라는 지시에 따라 단계 2 이후는 시작하지 않아요.

## 2026-09-26 · Ad Astra 계열 누적 stable.4

- 다음 계열 요청에 따라 Ad Astra와 Giselle Addon의 일반 언어 999키를 검수했어요.
  현재 JAR 후보 재사용 421·교정 155·신규 한국어 393·후보 없는 원문 표기 유지 30키예요.
- Astrodux 35파일·99페이지·165문구를 현재 영어 구조로 작성했어요.
  후보 재사용 42·교정 56·신규 한국어 65·원문 고유명사 유지 2문구예요.
- 현재 퀘스트 구조 66챕터에 관련 참조가 없고 KubeJS는 제작법·태그 참조뿐이므로 변경하지 않았어요.
- 전체 JSON 1,800/SNBT 76/JS 27개와 언어·가이드 보호 문자열, 기존 파일 해시,
  ZIP 두 개의 CRC·내용, 저장소 전체 Ruff 검사를 통과했어요.
- 커밋 단위: 언어 `2e589ee`, 가이드·관련 표시 경로 `43b5f70`, 이후 stable.4 배포·적용 기록.
- 기존 스크립트로 폴더팩의 이번 번역 37파일만 적용했고, 그 외 파일과 options.txt는 보존했어요.
  현재 활성 팩은 stable.1 ZIP이므로 누적 stable.4 ZIP을 활성화해야 해요. 게임 화면은 미검증이에요.
- [완료 보고](ad_astra_completion.md), `ad_astra_apply.json`,
  `8.1-stable.4_stable_validation.json`과 `../manifests/8.1-stable.4_packages.json`에 근거를 남겨요.
- Logistics Network 이후는 시작하지 않았어요.

## 2026-09-27 · Logistics Networks 누적 stable.5

- 이전 계획서 3개와 작업 관련 Markdown 자동 커밋 규칙을 `9228eea`로 커밋했어요.
- 현재 영어 454키 전체를 검수해 `7aac04a`로 커밋했어요. 가이드 등록 2키를 추가한 최종
  언어 파일은 456키이며 신규 한국어 436·기존 한국어 재사용 0·원문 유지 20키예요.
- GuideME 17페이지와 이름·설명, 원문 앵커·fallback 표시 경로를 `6fbd2b1`로 커밋했어요.
- FTB Quests 1,000파일·66챕터와 KubeJS 871파일에서 관련 참조는 없었어요. override는 같아요.
- 누적 JSON 1,802/SNBT 76/JS 27개 검증과 ZIP 두 개의 CRC·전체 내용 대조를 통과했어요.
- 게임 종료 상태에서 19개 파일만 `game_root`의 폴더팩에 적용했고 범위 밖 변경은 없어요.
  개인 설정은 보존했어요. 선택된 팩은 stable.1 ZIP이므로 새 팩 활성화와 실제 화면 확인이 남아 있어요.
- [완료 보고](logisticsnetworks_completion.md), [가이드 근거](logisticsnetworks_guide.md),
  [전체 검증](../../../../versions/8.1/reports/8.1-stable.5_stable_validation.json), [패키지 목록](../../../../versions/8.1/manifests/8.1-stable.5_packages.json)에 기록해요.
- 이번 작업은 여기서 종료해요. 다음 대상은 Step Crafter 79키예요.

## 2026-09-27 · Step Crafter 누적 stable.6

- 현재 0.1.8 영어 79키 전체를 번역·검수하고 `8a670aa`로 커밋했어요.
- 신규 한국어 78키·기존 한국어 재사용 0키·공식 모드명 원문 유지 1키예요.
- 별도 가이드는 없고, 색상 제작법 발전 과제 48파일에 표시 문구가 없어요.
- FTB Quests 1,000파일·66챕터와 KubeJS 871파일에 관련 참조가 없어 수정하지 않았어요.
- 전체 JSON 1,803/SNBT 76/JavaScript 27개와 기존 번역 보존 검사를 통과했어요.
- stable.6 ZIP 두 개의 루트·CRC·전체 내용 해시를 확인했어요. override는 stable.5와 같아요.
- 게임 종료 상태에서 언어 1파일만 `game_root` 폴더팩에 적용했어요. 범위 밖 변경과 개인 설정
  변경은 없어요. 현재 활성 팩은 stable.1 ZIP이므로 새 팩 활성화와 실제 화면 확인이 남아 있어요.
- [완료 보고](stepcrafter_completion.md), [전체 검증](../../../../versions/8.1/reports/8.1-stable.6_stable_validation.json),
  [패키지 목록](../../../../versions/8.1/manifests/8.1-stable.6_packages.json), [적용 기록](../../../../versions/8.1/reports/stepcrafter_apply.json)을 남겼어요.
- 단계 2의 파일 작업을 마쳤어요. 다음 대상은 Better Advanced Tooltips 5키예요.

## 2026-09-28 · Better Advanced Tooltips 누적 stable.7

- 현재 영어 설정 5키를 모두 신규 번역했어요. 기존 한국어 재사용은 0키예요.
- 별도 가이드와 FTB Quests·KubeJS 관련 참조는 없어요. `Fuel:`과 오류 안내는 코드 직접 표시로
  확인해 원문 유지 항목으로 기록했어요. 보조 번역 코드는 추가하지 않았어요.
- 전체 JSON 1,804/SNBT 76/JavaScript 27개, 기존 번역 보존, ZIP 두 개의 CRC·전체 내용 검사를 통과했어요.
- 원본 6,365파일의 조사 전후 상태가 같았고, 게임 종료 상태에서 새 언어 파일 1개만 적용했어요.
  범위 밖 파일과 개인 설정은 보존했어요. 선택 팩은 stable.1이므로 새 팩 활성화가 필요해요.
- [완료 보고](betteradvancedtooltips_completion.md), [배포 안내](../../releases/8.1-stable.7.md),
  [패키지 목록](../../../../versions/8.1/manifests/8.1-stable.7_packages.json)에 근거를 남겨요.
- 실제 게임 화면은 미검증이에요. 다음 대상은 Borderless Window 21키예요.

## 2026-09-29 · 품질 재검수 1순위 누적 stable.8

- 팩 공통 진행 퀘스트 19파일 2,023키를 현재 영어와 다시 대조해 575키를 고치고 1,448키를 유지했어요.
- 언어 5개 네임스페이스 67키 중 3키, KubeJS 2파일 8줄을 고쳤어요. 신규 번역은 없어요.
- 전체 JSON 1,804/SNBT 76/JavaScript 27개, 재검수 누적 검증, ZIP 두 개의 CRC·전체 내용 검사를 통과했어요.
- 게임 종료 상태에서 23파일만 선택 적용했고 예상 밖 변경과 개인 설정 변경은 없었어요.
- [재검수 보고](../../rereview/quality_rereview_pack_progress.md), [배포 안내](../../releases/8.1-stable.8.md),
  [패키지 목록](../../../../versions/8.1/manifests/8.1-stable.8_packages.json)에 근거를 남겨요.
- 실제 게임 화면은 미검증이에요. 다음은 재검수 2순위 공통 UI예요.

## 2026-09-29 · 품질 재검수 2순위 1부 누적 stable.9

- JEI·Jade·FTB Quests·Chunks·Teams·Ultimine·Essentials·Filter System 언어 2,197키를 다시 대조해
  142키를 고치고 2,055키를 유지했어요. 퀘스트·KubeJS·신규 번역 변경은 없어요.
- 재검수 누적 검증, 안정판 검증, ZIP 두 개의 CRC·전체 내용 검사를 통과했어요.
- 게임 종료 상태에서 언어 7파일과 pack.mcmeta만 선택 적용했고 예상 밖 변경은 없었어요.
- [재검수 보고](../../rereview/quality_rereview_common_ui.md), [배포 안내](../../releases/8.1-stable.9.md),
  [패키지 목록](../../../../versions/8.1/manifests/8.1-stable.9_packages.json)에 근거를 남겨요.
- 실제 게임 화면은 미검증이에요. 다음은 2순위 2부(JourneyMap·Curios·Waystones·나침반)예요.

## 2026-09-29 · 1·2순위 용어 교체 누적 stable.10

- 새 용어 기준(스폰·엔티티·쿨타임·생물 군계·단축 바·키 지정)을 1순위 퀘스트 34키·KubeJS 3줄과
  2순위 1부 언어 68키에 반영했어요. 신규 번역은 없어요.
- 재검수 누적 검증, 안정판 검증, ZIP 두 개의 CRC·전체 내용 검사를 통과했어요.
- 게임 종료 상태에서 17파일만 선택 적용했고 예상 밖 변경은 없었어요. 표시 경로 감사 4개를 갱신했어요.
- [용어 교체 보고](../../rereview/quality_rereview_term_pass.md), [배포 안내](../../releases/8.1-stable.10.md),
  [패키지 목록](../../../../versions/8.1/manifests/8.1-stable.10_packages.json)에 근거를 남겨요.
- 실제 게임 화면은 미검증이에요. 다음은 2순위 2부(JourneyMap·Curios·Waystones·나침반)예요.

## 2026-09-29 · 품질 재검수 2순위 2부 누적 stable.11

- JourneyMap·Curios·Waystones·Nature's Compass·Explorer's Compass 언어 2,644키를 다시 대조해 177키를
  고치고 2,467키를 유지했어요. Opus·Sonnet 분업 시험 운영으로 진행했고 신규 번역은 없어요.
- 재검수 누적 검증, 안정판 검증, ZIP 두 개의 CRC·전체 내용 검사를 통과했어요.
- 게임 종료 상태에서 언어 5파일과 pack.mcmeta만 선택 적용했고 예상 밖 변경은 없었어요.
- [재검수 보고](../../rereview/quality_rereview_common_ui_2.md), [배포 안내](../../releases/8.1-stable.11.md),
  [패키지 목록](../../../../versions/8.1/manifests/8.1-stable.11_packages.json)에 근거를 남겨요.
- 실제 게임 화면은 미검증이에요. 다음은 3순위 Sophisticated 계열이에요.

## 2026-09-29 · 품질 재검수 3순위 누적 stable.12

- Sophisticated Core·Backpacks·Storage·Storage In Motion 언어 1,137키를 다시 대조해 112키를 고치고
  1,025키를 유지했어요. Sonnet 워커 분업으로 진행했고 신규 번역은 없어요.
- 재검수 누적 검증, 안정판 검증, ZIP 두 개의 CRC·전체 내용 검사를 통과했어요.
- 게임 종료 상태에서 언어 파일과 pack.mcmeta만 선택 적용했어요.
- [재검수 보고](../../rereview/quality_rereview_sophisticated.md), [배포 안내](../../releases/8.1-stable.12.md),
  [패키지 목록](../../../../versions/8.1/manifests/8.1-stable.12_packages.json)에 근거를 남겨요.
- 실제 게임 화면은 미검증이에요. 다음은 4순위 인벤토리·정보·가이드 UI예요.

## 2026-09-29 · 품질 재검수 4순위 누적 stable.13

- Corail Tombstone·Lootr·Tempad·Enchantment Descriptions 등 20개 모드 언어 2,443키를 다시 대조해
  210키를 고치고 2,233키를 유지했어요. Sonnet 워커 2개 분업으로 진행했고 신규 번역은 없어요.
- 재검수 누적 검증, 안정판 검증, ZIP 두 개의 CRC·전체 내용 검사를 통과했어요.
- 게임 종료 상태에서 바뀐 언어 14파일과 pack.mcmeta만 선택 적용했어요.
- [재검수 보고](../../rereview/quality_rereview_info_ui.md), [배포 안내](../../releases/8.1-stable.13.md),
  [패키지 목록](../../../../versions/8.1/manifests/8.1-stable.13_packages.json)에 근거를 남겨요.
- 실제 게임 화면은 미검증이에요. 다음은 5순위 초반 기반 도구·기계·물류예요.

## 2026-09-29 · 품질 재검수 5순위와 보류 용어 확정 누적 stable.14

- 보류 용어 5개와 1~4순위 불확실 항목을 확정해 앞선 계열 62키에 반영했어요.
- 초반 기반 도구·기계·물류 20개 모드 언어 1,769키를 다시 대조해 126키를 고치고 1,643키를 유지했어요.
  Quarry 기계 뜻의 1순위 퀘스트 문장 5키도 고쳤어요. 신규 번역은 없어요.
- 재검수 누적 검증, 안정판 검증, ZIP 두 개의 CRC·전체 내용 검사를 통과했어요.
- 게임 종료 상태에서 stable.13 이후 바뀐 29파일만 선택 적용했고 표시 경로 감사 4개를 갱신했어요.
- [재검수 보고](../../rereview/quality_rereview_early_infra.md), [배포 안내](../../releases/8.1-stable.14.md),
  [패키지 목록](../../../../versions/8.1/manifests/8.1-stable.14_packages.json)에 근거를 남겨요.
- 실제 게임 화면은 미검증이에요. 다음은 6순위 Allthemodium·ATM 광물이에요.

## 2026-09-29 · 품질 재검수 6순위 Allthemodium·ATM 광물 누적 stable.15

- Allthemodium·All The Ores·All The Compressed 등 5개 모드 언어 2,662키를 다시 대조해 201키를 고치고
  2,461키를 유지했어요. 압축 블록 1,796키는 원래 블록 이름과 규칙 대조했어요. 신규 번역은 없어요.
- Allthemodium Patchouli 안내서 표시 필드 47개를 다시 검토해 4필드를 고쳤어요.
- 재검수 누적 검증(안내서 구조·태그 검사 추가), 안정판 검증, ZIP 두 개의 CRC·전체 내용 검사를 통과했어요.
- 게임 종료 상태에서 stable.14 이후 바뀐 9파일만 선택 적용했어요. 표시 경로 감사는 변화 없어요.
- [재검수 보고](../../rereview/quality_rereview_atm_ores.md), [배포 안내](../../releases/8.1-stable.15.md),
  [패키지 목록](../../../../versions/8.1/manifests/8.1-stable.15_packages.json)에 근거를 남겨요.
- 실제 게임 화면은 미검증이에요. 다음은 7순위 Applied Energistics 2와 애드온이에요.

## 2026-09-30 · 품질 재검수 7순위 Applied Energistics 2와 애드온 누적 stable.16

- AE2와 애드온 17개 모드 언어 2,099키 중 42키, 퀘스트 266키 중 24키를 고치고 GuideME 가이드 223파일 중
  129파일에서 263곳을 고쳤어요. MEGA Cells 천령 금속 이름에 맞춰 압축 블록 27키도 바꿨어요. 신규 번역은 없어요.
- 가이드 조각 교체 도구와 누적 검증의 마크다운 검사를 추가했어요.
- 재검수 누적 검증, 안정판 검증, ZIP 두 개의 CRC·전체 내용 검사를 통과했어요.
- 게임 종료 상태에서 stable.15 이후 바뀐 140파일만 선택 적용했고 표시 경로 감사 4개를 갱신했어요.
- [재검수 보고](../../rereview/quality_rereview_ae2.md), [배포 안내](../../releases/8.1-stable.16.md),
  [패키지 목록](../../../../versions/8.1/manifests/8.1-stable.16_packages.json)에 근거를 남겨요.
- 실제 게임 화면은 미검증이에요. 다음은 8순위 Mekanism 계열이에요.

## 2026-09-30 · 품질 재검수 8순위 Mekanism 계열 누적 stable.17

- Mekanism 계열 8개 모드 언어 5,216키 중 1,398키, 퀘스트 468키 중 296키, KubeJS 툴팁 1줄을 고쳤어요.
  기초 전력 퀘스트의 `에틸렌`도 `에텐`으로 맞췄어요. 신규 번역은 없어요.
- 재검수 누적 검증, 안정판 검증, ZIP 두 개의 CRC·전체 내용 검사를 통과했어요.
- 게임 종료 상태에서 stable.16 이후 바뀐 12파일만 선택 적용했고 표시 경로 감사 4개를 갱신했어요.
- [재검수 보고](../../rereview/quality_rereview_mekanism.md), [배포 안내](../../releases/8.1-stable.17.md),
  [패키지 목록](../../../../versions/8.1/manifests/8.1-stable.17_packages.json)에 근거를 남겨요.
- 실제 게임 화면은 미검증이에요. 다음은 9순위 Mystical Agriculture예요.

## 2026-10-01 · 품질 재검수 9순위 Mystical Agriculture 누적 stable.18

- Mystical Agriculture·Agradditions 언어 849키 중 60키, 퀘스트 277키 중 140키, 작물 설정 이름 3개를 고쳤어요.
  ATM의 별 퀘스트의 `경험치 정수`도 `경험치 에센스`로 맞췄어요. 신규 번역은 없어요.
- 재검수 누적 검증, 안정판 검증, ZIP 두 개의 CRC·전체 내용 검사를 통과했어요.
- 게임 종료 상태에서 stable.17 이후 바뀐 8파일만 선택 적용했고 표시 경로 감사 4개를 갱신했어요.
- [재검수 보고](../../rereview/quality_rereview_mystical.md), [배포 안내](../../releases/8.1-stable.18.md),
  [패키지 목록](../../../../versions/8.1/manifests/8.1-stable.18_packages.json)에 근거를 남겨요.
- 실제 게임 화면은 미검증이에요. 다음은 10순위 Apotheosis 계열·Gateways예요.

## 2026-10-22 · 사용자 제보 수정 누적 stable.19

- 네더 시련 금고가 열리지 않던 문제를 고쳤어요. 금고 설정만 한국어 열쇠 이름이고 시련 생성기
  전리품은 영어 이름이던 불일치라, 열쇠 전리품 2개를 같은 한국어 이름으로 추가했어요.
  산출물이 바꾼 금고 10개를 실제 전리품과 대조해 모두 일치함을 확인했어요(Dungeons Arise 정상).
- 퀘스트 `&` 표기 오류 13키와 Forbidden & Arcanus 음역 2곳을 고치고 `& 이스케이프 오류` 검증을 더했어요.
- Modern UI + AE2 가이드 글자 겹침 주의를 배포 안내와 README에 적었어요.
- 재검수 누적 검증, 안정판 검증, ZIP 두 개의 CRC·전체 내용 검사를 통과했어요.
- 게임 종료 상태에서 stable.18 이후 바뀐 7파일만 선택 적용했고 표시 경로 감사 4개를 갱신했어요.
- [수정 보고](../../rereview/quality_rereview_user_feedback.md), [배포 안내](../../releases/8.1-stable.19.md),
  [패키지 목록](../../../../versions/8.1/manifests/8.1-stable.19_packages.json)에 근거를 남겨요.
- 실제 게임 화면은 미검증이에요. 다음은 10순위 Apotheosis 계열·Gateways예요.

## 2026-12-20 · 글꼴 자글거림 개선 누적 stable.20

- 글자를 부드럽게 줄이는 셰이더 2개를 리소스팩에 더했어요. 번역 문구는 stable.19와 같아요.
- 같은 셰이더의 시험판을 사용자가 8.1 게임에서 켜 글자가 깔끔해졌다고 확인했어요.
- 선택 적용만 해 온 게임 폴더에 Auroral·Neo Vitae 리소스팩 파일 31개와 퀘스트 2개가 예전
  상태로 남아 있던 것을 발견해 함께 채웠어요. 배포 ZIP에는 원래 들어 있었어요.
- FTB Quests Lang Splitter가 stable.19 적용분을 `ko_kr.snbt`에 합치면서 감사 기록과 파일 목록이
  달라졌어요. 합쳐진 내용이 산출물과 같을 때만 받아들이는 검사를 `refresh_route_audits.py`에 더했어요.
- 재검수 누적 검증, 안정판 검증, ZIP 두 개의 CRC·전체 내용 검사를 통과했어요.
- [작업 보고](text_shader.md), [적용 기록](../../../../versions/8.1/reports/text_shader_apply.json),
  [배포 안내](../../releases/8.1-stable.20.md),
  [패키지 목록](../../../../versions/8.1/manifests/8.1-stable.20_packages.json)에 근거를 남겨요.

## 2026-12-22 · 자주 쓰는 모드 문장·이름 정상화 누적 stable.21

- 품질 재검수 10~17순위와 1~9순위 재점검을 한 배포로 묶었어요. stable.20 이후 언어 파일 99개에서 5,176키, 퀘스트 파일 38개에서
  1,160키를 고쳤고 가이드북과 KubeJS 문구도 다듬었어요.
- FTB Library 113키, Mekanism Ponder 설명 등 KubeJS 151키, 탐험가의 나침반 구조물 이름 22개, Productive 공용 라이브러리 27키를
  새로 넣었어요.
- 퀘스트 구조 파일 6개가 게임 폴더와 다른 것을 확인했어요. 게임이 저장하면서 붙인 이미지 ID, 순서, 아이템 수량 표기 차이뿐이고 요구
  수량은 같아서 산출물을 그대로 배포해요.
- 재검수 누적 검증, 안정판 검증, ZIP 두 개의 CRC·전체 내용 검사를 통과했어요.
- 번역은 계열마다 이미 선택 적용했으므로 게임 종료 상태에서 `pack.mcmeta`만 적용했어요. 원래 파일은
  `temp/backups/20261222_163015_724087/`에 있어요.
- [배포 안내](../../releases/8.1-stable.21.md), [패키지 목록](../../../../versions/8.1/manifests/8.1-stable.21_packages.json)에 근거를 남겨요.
- 바뀐 문구의 게임 화면은 아직 전부 확인하지 않았어요. 다음은 18순위 Silent Gear 계열이에요.

## 2026-12-22 · 마법·모험·차원 모드 문장·이름 정상화 누적 stable.22

- 품질 재검수 18~26순위와 사용자 의견 반영(`녹은 ~`, `석류석`)을 한 배포로 묶었어요. stable.21 이후 언어 파일 44개에서 9,051키,
  퀘스트 파일 20개에서 1,112키를 고쳤고 안내서와 KubeJS 문구도 다듬었어요. 새로 넣은 키는 없어요.
- 퀘스트 구조 파일은 stable.21과 같아요. 게임 폴더와 다른 6개를 다시 비교했고, 차이는 그때처럼 게임이 저장하며 붙인 이미지 ID, 순서,
  아이템 수량 표기뿐이에요. 빠진 퀘스트 ID는 없어서 산출물을 그대로 배포해요.
- 재검수 누적 검증, 안정판 검증, ZIP 두 개의 CRC·전체 내용 검사를 통과했어요.
- 번역은 계열마다 이미 선택 적용했으므로 게임 종료 상태에서 `pack.mcmeta`만 적용했어요. 원래 파일은
  `temp/backups/20261222_211905_363585/`에 있어요.
- [배포 안내](../../releases/8.1-stable.22.md), [패키지 목록](../../../../versions/8.1/manifests/8.1-stable.22_packages.json)에 근거를 남겨요.
- 바뀐 문구의 게임 화면은 아직 전부 확인하지 않았어요. 다음은 27순위 PneumaticCraft예요.

## 2026-12-22 · 번역 누락 보충 누적 stable.23

- [번역 누락 보충](missing_translation.md)을 배포했어요. stable.22 이후 화면 문구 5,645키(영어로 나오던 것 4,911키)와 안내서
  1,071문장을 추가하고 기존 값 86키를 고쳤어요. ZIP 기준 새 파일은 316개, 바뀐 파일은 28개이고 빠진 파일은 없어요.
- 퀘스트 구조 파일은 stable.22와 같아요. 게임 폴더와 다른 6개는 산출물의 ID가 게임 파일에 모두 있어 그대로 배포해요.
- 재검수 누적 검증, 안정판 검증, ZIP 두 개의 CRC·전체 내용 검사를 통과했어요.
- 번역은 이미 선택 적용했으므로 게임 종료 상태에서 `pack.mcmeta`만 적용했어요. 원래 파일은
  `temp/backups/20261222_232349_731123/`에 있어요.
- [배포 안내](../../releases/8.1-stable.23.md), [패키지 목록](../../../../versions/8.1/manifests/8.1-stable.23_packages.json)에 근거를 남겨요.
- 새 문구의 게임 화면은 아직 확인하지 않았어요. 재검수를 다시 시작하면 27순위 PneumaticCraft예요.

## 2026-12-23 · 재검수 27~34순위 누적 stable.24

- 재검수 27~34순위를 묶어 배포했어요. stable.23 이후 언어 37개 네임스페이스 8,572키, 퀘스트 20개 파일 559키, 안내서 751파일,
  KubeJS `tooltips.js` 8줄이 바뀌었어요. 새로 번역한 키는 없어요. ZIP 기준 바뀐 파일은 810개이고 새 파일과 빠진 파일은 없어요.
- 퀘스트 구조 파일은 stable.23과 같아요.
- 재검수 누적 검증, 안정판 검증, ZIP 두 개의 CRC·전체 내용 검사를 통과했어요.
- 번역은 이미 선택 적용했으므로 게임 종료 상태에서 `pack.mcmeta`만 적용했어요. 원래 파일은
  `temp/backups/20261223_095034_437192/`에 있어요.
- 게임이 합쳐 둔 `ko_kr.snbt`와 합치기를 기다리는 챕터 21개를 더하면 산출물의 퀘스트 문구와 모두 같아요.
- [배포 안내](../../releases/8.1-stable.24.md), [패키지 목록](../../../../versions/8.1/manifests/8.1-stable.24_packages.json)에 근거를 남겨요.
- 바뀐 문구의 게임 화면은 아직 확인하지 않았어요. 다음 재검수는 35순위 MineColonies 계열이에요.

## 2026-12-23 · 재검수 35~40순위 누적 stable.25

- 재검수 35~40순위를 묶어 배포했어요. stable.24 이후 언어 76개 네임스페이스 8,422키, 퀘스트 5개 파일 83키, 안내서·도움말·예제 282파일이
  바뀌었어요. 새로 번역한 키는 없어요. ZIP 기준 바뀐 파일은 버전 표시를 포함해 364개이고 새 파일과 빠진 파일은 없어요.
- 재검수 누적 검증, 안정판 검증, ZIP 두 개의 CRC·전체 내용 검사를 통과했어요.
- 번역은 이미 선택 적용했으므로 게임 종료 상태에서 `pack.mcmeta`만 적용했어요. 원래 파일은 `temp/backups/20261223_144555_569280/`에 있어요.
- [배포 안내](../../releases/8.1-stable.25.md), [패키지 목록](../../../../versions/8.1/manifests/8.1-stable.25_packages.json)에 근거를 남겨요.
- 바뀐 문구의 게임 화면은 아직 확인하지 않았어요. 다음 재검수는 41순위 건축·장식 대량 변형이에요.

## 2026-12-23 · 재검수 41-1 BiblioCraft 계열

- 41순위 건축·장식 대량 변형을 네 묶음으로 나누고 첫 묶음을 끝냈어요. 언어 3개 22,431키를 전부 읽고 488키를 고쳤어요.
- 검증을 적용 전과 후에 통과했고 게임에 2파일을 적용했어요. 원래 파일은 `temp/backups/20261223_153737_184263/`에 있어요.
- 자세한 내용은 [재검수 보고](../../rereview/quality_rereview_building_biblio.md)에 있어요. 다음은 41-2예요.

## 2026-12-23 · 재검수 41-2 가구·색 블록·조명·유리

- 언어 13개 5,642키를 전부 읽고 553키를 고쳤어요. 이름을 맞추려고 Create 2키와 Create: Dragons Plus 5키도 고쳤어요.
- 검증을 적용 전과 후에 통과했고 게임에 10파일을 적용했어요. 원래 파일은 `temp/backups/20261223_155621_288531/`에 있어요.
- 자세한 내용은 [재검수 보고](../../rereview/quality_rereview_building_furniture.md)에 있어요. 다음은 41-3이에요.

## 2026-12-23 · 재검수 41-3 Macaw's 11개 모드

- 언어 11개 3,456키를 전부 읽고 417키를 고쳤어요. 건축 팁 퀘스트 1키도 고쳤어요.
- 뜻이 애매한 이름은 JAR 안의 그림, 모형, 제작법을 보고 정했어요.
- 검증을 적용 전과 후에 통과했고 게임에 11파일을 적용했어요. 원래 파일은 `temp/backups/20261223_161035_367247/`에 있어요.
- 자세한 내용은 [재검수 보고](../../rereview/quality_rereview_building_macaws.md)에 있어요. 다음은 41-4예요.

## 2026-12-23 · 재검수 41-4 Chipped·Chisel·Rechiseled

- 언어 4개 13,938키를 전부 읽고 4,407키를 고쳤어요. 무늬 하나가 재료 수십 가지에 되풀이돼서 키 수가 많아요.
- 뜻이 애매한 무늬 이름은 JAR 안의 그림을 보고 정했어요.
- 검증을 적용 전과 후에 통과했고 게임에 4파일을 적용했어요. 원래 파일은 `temp/backups/20261223_163221_431962/`에 있어요.
- 자세한 내용은 [재검수 보고](../../rereview/quality_rereview_building_chisel.md)에 있어요. 이것으로 1~41순위 재검수를 모두 마쳤어요.

## 2026-12-23 · 재검수 41순위 누적 stable.26

- 재검수 41순위(41-1~41-4)를 묶어 배포했어요. stable.25 이후 언어 26개 네임스페이스 5,872키와 퀘스트 1개 파일 1키가 바뀌었어요.
  새로 번역한 키는 없어요. ZIP 기준 바뀐 파일은 버전 표시를 포함해 28개이고 새 파일과 빠진 파일은 없어요.
- 재검수 누적 검증, 안정판 검증, ZIP 두 개의 CRC·전체 내용 검사를 통과했어요.
- 번역은 이미 선택 적용했으므로 게임 종료 상태에서 `pack.mcmeta`만 적용했어요. 원래 파일은 `temp/backups/20261223_164010_654150/`에 있어요.
- 게임이 합쳐 둔 `ko_kr.snbt`에는 stable.25와 이번 배포에서 고친 퀘스트 문구 84개가 아직 옛 값이에요. 새 파일 5개가 들어가 있어 다음 실행 때 합쳐져요.
- [배포 안내](../../../releases/8.1-stable.26.md), [패키지 목록](../../../../versions/8.1/manifests/8.1-stable.26_packages.json)에 근거를 남겨요.
- 바뀐 문구의 게임 화면은 아직 확인하지 않았어요. 계획한 1~41순위 재검수와 배포를 모두 마쳤어요.
