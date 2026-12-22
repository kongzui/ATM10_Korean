---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: ME 입출력 포트
  icon: io_port
  position: 210
categories:
- devices
item_ids:
- ae2:io_port
---

# ME 입출력 포트

<BlockImage id="io_port" p:powered="true" scale="8" />

ME 입출력 포트는 [저장 셀](../items-blocks-machines/storage_cells.md)을 빠르게 채우거나 비워
[네트워크 저장소](../ae2-mechanics/import-export-storage.md)로 보내거나 그곳에서 가져옵니다.

<ItemLink id="certus_quartz_wrench" />로 회전할 수 있습니다.

## 설정

*   셀이 비었을 때, 가득 찼을 때 또는 작업이 끝났을 때 셀을 출력 슬롯으로 옮기도록 설정할 수 있습니다.
*   <ItemLink id="redstone_card" />를 장착하면 여러 레드스톤 조건을 선택할 수 있습니다.
*   GUI 가운데의 화살표로 전송 방향을 설정합니다. 셀에서 [네트워크 저장소](../ae2-mechanics/import-export-storage.md)로 보내거나,
    저장소에서 셀로 보낼 수 있습니다.

## 업그레이드

ME 입출력 포트는 다음 [업그레이드](upgrade_cards.md)를 지원합니다.

*   <ItemLink id="speed_card" />는 작업당 이동량을 늘립니다.
*   <ItemLink id="redstone_card" />는 신호가 있을 때, 신호가 없을 때 또는 펄스당 한 번 작동하는 레드스톤 제어를 추가합니다.

## 제작법

<RecipeFor id="io_port" />
