# ATM10 한국어 번역

All the Mods 10(ATM10)의 모드 문구, 퀘스트, 안내서를 한국어로 옮기는 저장소예요. 모든 모드를 번역하고 전체를 한 번씩
다시 다듬었어요. 원본 모드 JAR은 수정하지 않아요.

## 현재 배포: 8.1-stable.27 / 7.1-stable.1

- [8.1 설치·업데이트 안내](docs/releases/8.1-stable.27.md)
- [7.1 설치·업데이트 안내](docs/releases/7.1-stable.1.md)
- 배포 파일: `temp/releases/8.1-stable.27/`와 `temp/releases/7.1-stable.1/`에 ZIP 두 개씩. ZIP은 Git에 포함하지 않아요.
- [지난 배포 안내](docs/done/releases/)

리소스팩 ZIP은 `resourcepacks/`에 넣고 활성화해요. override ZIP은 인스턴스 루트에 `config/`와 `kubejs/`를
병합하는 용도예요. 두 ZIP의 설치 위치가 달라요.

**알아 둘 점**

- Modern UI와 AE2 가이드를 한국어와 함께 쓰면 가이드 글자가 겹칠 수 있어요(글꼴 렌더링 호환 문제).
- 게임 안에서 번역 ZIP을 바꾸다 꺼지면 다시 실행하세요. 바꾼 설정은 저장돼 있어요.
- 예전 배포에 있던 보조 번역 코드 네 개는 주석만 있는 파일로 바뀌었어요. **override도 덮어써야 꺼져요.**
  코드에 박힌 일부 문구는 영어로 나와요. 이유는 [보조 번역 문서](docs/AUXILIARY_TRANSLATION_SCRIPTS.md)에 있어요.
- 7.1에서 8.1로 단축키를 옮기려면 [단축키 이전 안내](docs/KEYBIND_MIGRATION.md)를 보세요.

## 문서

| 문서 | 내용 |
|---|---|
| [문서 안내](docs/README.md) | 무엇을 하려면 어떤 문서를 볼지 |
| [PLAN](PLAN.md) | 지금 남은 일 |
| [AGENTS](AGENTS.md) | 안전, 번역, 검증, Git 규칙의 원본 |
| [용어집](glossary/README.md) | 확정 용어와 이름 짓기 기준 |
| [모드 현황](docs/MOD_STATUS.md) | 모드별 소속, 관련 퀘스트, 예전 작업 기록 |
| [재검수 안내서](docs/REREVIEW_GUIDE.md) | 번역을 다시 다듬는 순서, 기준, 요령 |
| [버전업 안내서](docs/VERSION_UPGRADE_GUIDE.md) | 새 ATM10 버전에 맞추는 순서 |
| [끝난 기록](docs/done/README.md) | 지난 계획, 보고서, 배포 안내 |

## 사용법

고치고 싶은 것을 그대로 요청하면 돼요.

> 게임에서 이 문장이 어색해요: (문장이나 화면 사진)

> ATM10이 새 버전으로 올라갔어요. 번역을 맞춰 줘.

완성하고 검증한 산출물은 Minecraft와 Java가 꺼져 있을 때 설정된 게임 폴더에 자동으로 적용해요.
조사나 문서 수정만 요청한 작업은 게임 폴더를 바꾸지 않아요.

## 디렉터리

- `glossary/`: 확정한 용어와 보류 중인 용어
- `docs/`: 지금 쓰는 안내서와 현재 배포 안내. 끝난 기록은 `docs/done/`
- `versions/<버전>/reports/`: 스크립트가 만드는 검증 기록
- `versions/<버전>/manifests/`: 다시 만들 수 있는 설치 파일·키 개수 목록
- `working/`: 번역 작업 중인 파일
- `output/<버전>/resourcepack/`: 해당 버전의 누적형 `ATM10_Korean` 리소스팩
- `output/<버전>/overrides/`: 해당 버전의 FTB Quests와 KubeJS 등 검수 완료본
- `output/<버전>/release.json`: 해당 output의 검증 상태와 전체 적용 허용 여부
- `version_context.json`: 기준 버전, 활성 목표 버전과 버전별 작업 공간
- `scripts/`: 조사, 검증과 적용 도구
- `temp/`: Git에서 제외하는 재생성 가능 임시 자료와 적용 백업

## 기기별 경로 설정

저장소 루트의 `local_paths.example.json`을 `local_paths.json`으로 복사한 뒤 현재 기기의 절대
경로를 `/` 형식으로 적습니다. `local_paths.json`은 Git에서 제외되므로 기기마다 다른 설정을
안전하게 유지할 수 있어요.

```json
{
  "source_root": null,
  "game_root": "C:/Users/your-name/curseforge/minecraft/Instances/ATM10"
}
```

- 원본 조회에는 `source_root`가 있으면 우선 사용하고, 없으면 `game_root`를 사용합니다.
- 적용할 때는 설정된 각 경로를 대상으로 하며, 둘 다 설정되어 있으면 둘 다 사용합니다.
- 보통은 현재 작업할 프로필 하나를 `game_root`에만 설정하면 됩니다. 별도의 깨끗한 기준 프로필을
  유지할 때만 `source_root`를 추가합니다.
- `--instance`를 지원하는 기존 명령에 단일 경로를 지정하면 로컬 설정 대신 그 경로를 사용합니다.

## 주요 명령

PowerShell에서 저장소 루트를 현재 폴더로 두고 실행합니다.

설치 모드와 번역 원본을 다시 조사하려면 다음 명령을 사용해요.

```powershell
python scripts/discover.py
```

이전 버전과 현재 설치 버전의 모드·언어·퀘스트·override 차이를 비교할 수 있어요.

```powershell
python scripts/compare_pack_versions.py `
  --base-instance "C:/이전/ATM10/인스턴스"
```

실제 경로의 작업 전후 상태를 기록하고 비교할 수 있어요.

```powershell
python scripts/snapshot_instance.py create
python scripts/snapshot_instance.py compare
```

검증된 누적 산출물의 적용 대상을 먼저 확인하고 적용하려면 다음 명령을 사용합니다.

```powershell
python scripts/apply_translations.py --dry-run
python scripts/apply_translations.py
```

버전 재기준화 중에는 전체 적용이 차단되며, 검증이 끝난 파일만 `--path`로 선택 적용해야 해요.
조사·빌드·검증·적용 스크립트는 `version_context.json`의 활성 버전에 해당하는 output만 사용해요.
현재 조사 결과는 `versions/<활성 버전>/manifests/`, 버전 차이 보고서는
`versions/<활성 버전>/reports/`에서 확인할 수 있어요.

현재 배포를 검증하고 ZIP을 다시 만들려면 다음 명령을 사용해요. 7.1은 `--version 7.1`로 바꿔요.

```powershell
python scripts/verify_stable_release.py --version 8.1
```

```powershell
python scripts/package_compat_release.py --version 8.1
```
