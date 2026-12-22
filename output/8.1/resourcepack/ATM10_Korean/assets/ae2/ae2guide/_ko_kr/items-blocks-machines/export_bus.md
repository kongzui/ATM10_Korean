---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: ME 반출 버스
  icon: export_bus
  position: 220
categories:
- devices
item_ids:
- ae2:export_bus
---

# ME 반출 버스

<GameScene zoom="8" background="transparent">
<ImportStructure src="../assets/blocks/export_bus.snbt" />
</GameScene>

반출 버스는 [네트워크 저장소](../ae2-mechanics/import-export-storage.md)에서 아이템과 유체(애드온이 있다면 그 밖의 대상도)를 꺼내
맞닿은 인벤토리로 보냅니다.

렉을 줄이기 위해 최근에 반출한 대상이 없으면 느리게 작동하는 "절전 모드"로 들어갑니다.
무언가를 성공적으로 반출하면 깨어나 최대 속도인 초당 4회 작업으로 가속합니다.

[케이블 부품](../ae2-mechanics/cable-subparts.md)으로 설치됩니다.

## 필터링

기본적으로 아무것도 반출하지 않습니다. 필터 슬롯에 넣은 아이템은 허용 목록으로 작동해 지정한 아이템만 반출합니다.

현재 인벤토리에 없는 아이템이나 유체도 JEI/REI에서 슬롯으로 끌어올 수 있습니다.

양동이나 유체 탱크 같은 유체 용기를 들고 우클릭하면 용기 아이템 대신 그 안의 유체를 필터로 설정합니다.

## 업그레이드

반출 버스는 다음 [업그레이드](upgrade_cards.md)를 지원합니다.

*   <ItemLink id="capacity_card" />는 필터 슬롯 수를 늘리고 필터 대상을 반출할 순서를 설정할 수 있게 합니다.
*   <ItemLink id="speed_card" />는 작업당 이동량을 늘립니다.
*   <ItemLink id="fuzzy_card" />는 내구도 수준으로 필터링하거나 아이템 NBT를 무시하게 합니다.
*   <ItemLink id="crafting_card" />는 필요한 아이템을 얻도록 [자동 제작](../ae2-mechanics/autocrafting.md) 시스템에 제작 요청을 보냅니다.
    가능하면 저장소에서 아이템을 꺼내거나, 항상 새 아이템의 제작을 요청하도록 설정할 수 있습니다.
*   <ItemLink id="redstone_card" />는 신호가 있을 때, 신호가 없을 때 또는 펄스당 한 번 작동하는 레드스톤 제어를 추가합니다.

## 속도

| 가속 카드 | 작업당 이동 아이템 수 |
|:-------------------|:--------------------------|
| 0                  | 1                         |
| 1                  | 8                         |
| 2                  | 32                        |
| 3                  | 64                        |
| 4                  | 96                        |

## 제작법

<RecipeFor id="import_bus" />
