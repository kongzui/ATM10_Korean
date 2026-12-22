---
navigation:
  title: "전기 신호기"
  icon: "electric_beacon"
  parent: extended_industrialization:machines.md
categories:
  - machines
item_ids:
  - extended_industrialization:electric_beacon
---

# 전기 신호기

<RecipeFor id="extended_industrialization:electric_beacon" />

전기 신호기는 물약을 소모해 주변의 모든 플레이어에게 효과를 주며, 효과 하나당 256 EU/t를 소모합니다. 신호기에서 물약이 지속되는 시간은 가장 짧은 효과의 지속 시간을 절반으로 줄인 값입니다. 물약은 대부분 효과가 하나뿐입니다. 예를 들어 8분짜리 신속의 물약을 신호기가 소모하면 256 EU/t를 쓰며 총 4분 동안 범위 안에 효과를 줍니다. 마찬가지로 40초짜리 거북 도사의 물약은 20초만 지속되지만, 효과가 두 개(속도 감소와 저항)라서 512 EU/t가 듭니다. 신호기는 물약을 계속 소모하므로, 끊김 없이 가동하려면 [양조기](brewery.md)로 자동화 순환 구조를 만드는 것이 좋습니다.

전기 신호기의 범위는 일반 신호기보다 넓으며, 강철 기계 케이싱을 제외한 아래쪽 층 수에 따라 정해집니다.

| 층 | 범위 |
|----|------|
| 1  | 30   |
| 2  | 50   |
| 3  | 70   |
| 4  | 90   |

<GameScene zoom="1.5" interactive={true} fullWidth={true}>
    <MultiblockShape controller="extended_industrialization:electric_beacon" />
    <MultiblockShape controller="extended_industrialization:electric_beacon" useBigShape={true} x="-9" y="2" z="-9" />
</GameScene>