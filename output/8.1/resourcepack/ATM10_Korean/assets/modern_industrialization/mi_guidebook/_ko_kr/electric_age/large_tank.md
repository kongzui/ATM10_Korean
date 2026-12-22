---
navigation:
  title: "대형 탱크"
  icon: "modern_industrialization:large_tank"
  position: 101
  parent: modern_industrialization:electric_age.md
item_ids:
  - modern_industrialization:large_tank
  - modern_industrialization:large_tank_hatch
---

# 대형 탱크

<GameScene zoom="1" interactive={true} fullWidth={true}>
    <MultiblockShape controller="large_tank" />
    <MultiblockShape controller="large_tank" useBigShape={true} x="-8" z="-2" />
</GameScene>

대형 탱크는 증기 같은 유체를 대량으로 저장하는 멀티블록입니다. 구조를 이루는 블록 하나(옆면 포함)당 유체 64양동이를 저장할 수 있습니다.

<Recipe id="modern_industrialization:electric_age/machine/large_tank_asbl" />

대형 탱크는 필요한 용량에 따라 여러 크기로 만들 수 있습니다. 제어기의 버튼을 눌러 크기 설정 패널을 여세요.

제어기 또는 대형 탱크 해치를 통해 연결한 파이프만 탱크에 접근할 수 있습니다.

제어기를 부수면 저장한 유체를 모두 잃으니 주의하세요!

대형 탱크 해치는 대형 탱크 블록의 연장 장치입니다. 우클릭하여 대형 탱크 메뉴를 열 수 있고, 연결한 파이프는 탱크 저장소에 직접 접근합니다.

<Recipe id="modern_industrialization:electric_age/machine/large_tank_hatch_asbl" />
