---
item_ids: [logisticsnetworks:dimensional_upgrade, logisticsnetworks:mekanism_chemical_upgrade, logisticsnetworks:ars_source_upgrade]
navigation:
  title: 특수 업그레이드
  parent: nodes/index.md
  icon: logisticsnetworks:dimensional_upgrade
  position: 5
---

# 특수 업그레이드

특수 업그레이드는 노드의 전송량 상한을 바꾸지 않는 대신 **새 기능**을 엽니다. 차원 간 전송, Mekanism 화학 물질, Ars Nouveau 마나입니다. 각각 업그레이드 슬롯 하나를 차지하며, 같은 노드의 [성능 업그레이드](upgrades-performance.md)와 함께 쓸 수 있습니다.

업그레이드 슬롯은 [필터 및 업그레이드](filters-upgrades.md) 패널에 있습니다. 같은 것은 중복해서 넣을 수 없지만 서로 다른 업그레이드는 함께 적용됩니다. 고급 노드라면 보통 네더라이트, 차원, Mekanism 화학 물질, Ars 마나를 하나씩 넣습니다.

## 차원 업그레이드

**차원 간 전송을 엽니다.** 이 업그레이드가 없으면 노드는 같은 차원의 노드하고만 통신합니다. 차원 업그레이드를 설치하면 다른 차원의 노드와 주고받을 수 있습니다. 오버월드와 네더, 엔드와 오버월드는 물론 모드 차원 사이도 됩니다.

**양쪽 모두에 있어야 합니다.** 송신 노드와 수신 노드 둘 다 차원 업그레이드가 필요합니다. 한쪽에만 설치해서는 안 됩니다. 차원을 건너 보내기 전에 양쪽 노드를 모두 확인합니다.

같은 차원 안에서는 추가 효과가 없습니다. 일반 전송은 이 업그레이드 없이도 됩니다.

<RecipeFor id="logisticsnetworks:dimensional_upgrade" />

## Mekanism 화학 물질 업그레이드

**화학 물질 채널 유형을 엽니다.** 이 업그레이드가 없으면 해당 노드에서는 [채널 설정](channel-settings.md)의 유형을 화학 물질로 바꿀 수 없습니다. 설치하면 유형이 화학 물질인 채널로 Mekanism 화학 물질(기체, 주입 물질, 안료, 슬러리)을 감지하고 전송합니다.

업그레이드는 채널을 설정한 그 노드에 효과가 있습니다. 화학 물질 송신에도 필요하고, 화학 물질 수신도 자기 노드에 따로 필요합니다. 화학 물질을 옮기지 않는 노드에는 필요 없습니다.

제작하고 사용하려면 **Mekanism** 모드가 설치되어 있어야 합니다. 아래 제작법은 Mekanism을 불러온 상태에서만 표시됩니다.

<RecipeFor id="logisticsnetworks:mekanism_chemical_upgrade" fallbackText="이 제작법을 사용하려면 Mekanism을 설치하세요." />

## Ars 마나 업그레이드

**마나 채널 유형을 엽니다.** Mekanism 화학 물질 업그레이드와 방식은 같고, 대상이 Ars Nouveau 마나입니다. 설치하면 채널 유형을 마나로 정해, Ars Nouveau의 마나 단지와 마나를 지원하는 다른 블록 사이에서 마나를 옮길 수 있습니다.

마나를 옮기는 노드는 송신이든 수신이든 각자 Ars 마나 업그레이드가 필요합니다.

제작하고 사용하려면 **Ars Nouveau** 모드가 설치되어 있어야 합니다. 아래 제작법은 Ars Nouveau를 불러온 상태에서만 표시됩니다.

<RecipeFor id="logisticsnetworks:ars_source_upgrade" fallbackText="이 제작법을 사용하려면 Ars Nouveau를 설치하세요." />
