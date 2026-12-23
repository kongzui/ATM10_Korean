# 지금 남은 일

ATM10 8.1의 전체 번역과 1~41순위 재검수가 끝났고, 최신 배포는 8.1-stable.26이에요. 끝난 작업 기록은
[예전 PLAN](docs/done/plans/PLAN_8.1.md)에 있어요. 규칙은 `AGENTS.md`, 문서 위치는 [문서 안내](docs/README.md)를 봐요.

## 다음 배포에 넣을 것

전체 점검에서 고친 언어 97키, 퀘스트 문구 8개, 스크립트 2개, 안내서 1쪽이 저장소에 들어 있어요. **드래곤의 눈 고장**과
**영어로 나오던 Macaw's Trapdoors 다락문 이름** 수정이 포함돼요.

- [ ] 게임을 끈 상태에서 바뀐 파일을 게임에 적용
- [ ] 적용한 뒤 `verify_stable_release.py`를 다시 돌리기. 누적 검증은 통과했지만, 안정판 검증은 게임이 퀘스트 한국어 파일을
  하나로 합쳐 둔 상태라 중간에 멈췄어요. 합쳐진 내용은 stable.26과 같은 것을 확인했어요.
- [ ] 8.1-stable.27 배포판 만들기([순서](docs/REREVIEW_GUIDE.md) 8장, 사용자가 만들자고 할 때)

## 고칠 후보

자세한 목록과 의견은 [전체 점검 보고서](docs/FINAL_AUDIT_REPORT.md)에 있어요.

- [ ] Create 등 퀘스트 97개의 빠진 색 강조 되살리기
- [ ] 모드마다 다른 이름(램프/조명, 탁자/테이블 등) 통일할지 정하기
- [ ] [되돌릴 만한 이름](docs/REVERT_CANDIDATES.md)에 의견 받기
- [ ] AE2 전용 검증기 3개를 8.1에 맞추기(지금은 누적 검증이 대신해요)

## 게임 화면에서 확인할 것

파일 검증으로는 알 수 없어서 화면을 직접 봐야 해요. 막히면 안 되는 것부터 적었어요.

- [ ] 기능: 드래곤의 눈, 네더 시련 금고 열기, 퀘스트의 `&` 표시, Macaw's Trapdoors 다락문 이름
- [ ] 늘 보는 화면: 메인 퀘스트 1~3장, JEI·Jade·FTB 설정, JourneyMap, Waystones, 나침반의 구조물 이름
- [ ] 기술 모드: PneumaticCraft 프로그래머, Logistics Networks, Step Crafter, Railcraft 탱크 이름, Oritech·RFTools 안내서
- [ ] 마법 모드: Mahou Tsukai·Theurgy·Neo Vitae·Nature's Aura 책
- [ ] 생활·장식 모드: MineColonies 대사와 연구, SecurityCraft 설명서, BiblioCraft 시계와 타자기, FramedBlocks, Chipped 무늬 이름
- [ ] 글자 모양: 셰이더팩을 켠 상태, 다른 그래픽카드
