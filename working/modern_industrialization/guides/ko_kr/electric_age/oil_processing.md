---
navigation:
  title: "석유 처리"
  icon: "modern_industrialization:diesel_bucket"
  position: 109
  parent: modern_industrialization:electric_age.md
item_ids:
  - modern_industrialization:oil_drilling_rig
  - modern_industrialization:mv_diesel_generator
---

# 석유 처리

<GameScene zoom="1.5" interactive={true} fullWidth={true}>
    <MultiblockShape controller="oil_drilling_rig" />
</GameScene>

석유 시추기는 드릴을 사용해 기반암 밑의 원유를 퍼올리는 거대한 멀티블록입니다. 네, 사실상 석유 채석기죠. 석유를 처리하면 엄청난 양의 부산물과 에너지를 얻을 수 있습니다!

<Recipe id="modern_industrialization:oil/oil_drilling_rig_asbl" />

멀티블록의 구조는 다음과 같습니다: 강철 기계 케이싱, 강철 파이프 기계 케이싱, 그리고 사슬입니다. 다른 멀티블록들처럼, 렌치를 든 상태에서 제어기를 바라보면 각 블록의 위치를 알 수 있습니다. 해치는 강철 기계 케이싱 자리에만 놓을 수 있으며, 최소한 아이템 입력 해치, 유체 출력 해치, 에너지 입력 해치 하나씩은 있어야 합니다.

원유는 여러 연료로 만들 수 있고, 고무 시트를 더 효율적으로 생산하는 데도 쓸 수 있습니다.

디젤 발전기는 다양한 연료들을 사용할 수 있습니다. REI에서 연료들의 에너지 생산량을 확인할 수 있습니다. 디젤 발전기는 최대 256 EU/t 의 전기를 생산하고, MV 케이블에만 연결됩니다.

<Recipe id="modern_industrialization:electric_age/machine/mv_diesel_generator_asbl" />

디젤 발전기는 필요할 때만 연료를 사용합니다. 하지만 지속적인 전력 공급이 필요하다면, 액체 연료를 대형 증기 보일러에 투입할 수 있습니다.

최고 온도의 대형 증기 보일러는 디젤 발전기보다 효율이 두 배 좋습니다.
