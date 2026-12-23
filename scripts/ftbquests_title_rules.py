"""FTB Quests 제목 생성과 감사에서 공유하는 예외 규칙이다."""

# 한국어 키가 없으면 FTB Quests는 아이템 이름이 아니라 영어 원문의 제목을 보여 준다.
# 영어에 제목이 있는 작업은 제목을 빼지 않으므로 지금은 비어 있다.
REDUNDANT_SINGLE_ITEM_TASK_IDS: set[str] = set()
