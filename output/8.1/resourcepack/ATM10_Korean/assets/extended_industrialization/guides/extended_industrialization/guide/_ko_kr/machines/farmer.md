---
navigation:
  title: "농사 기계"
  icon: "steam_farmer"
  parent: extended_industrialization:machines.md
categories:
  - machines
item_ids:
  - extended_industrialization:steam_farmer
  - extended_industrialization:electric_farmer
---

# 농사 기계

<Row>
	<RecipeFor id="extended_industrialization:steam_farmer" />
	<RecipeFor id="extended_industrialization:electric_farmer" />
</Row>

농사 기계는 제작법을 실행하는 일반적인 기계가 아닙니다. 대신 흙을 갈고 물을 대며, 작물과 식물, 나무를 심고 비료를 주고 수확합니다. 모든 작업을 켜야 작동하는 것은 아니며, 경우에 따라 일부 작업은 끄는 편이 좋습니다. 예를 들어 나무를 기를 때는 흙을 갈거나 물을 대지 않아야 합니다.

농사 기계는 에너지가 충분히 공급되지 않으면 작동하지 않습니다. 증기 농사 기계는 증기 32 EU/t, 전기 농사 기계는 64 EU/t가 필요합니다.

농사 기계 멀티블록에 필요한 흙은 `#extended_industrialization:farmer_dirt` 태그가 있는 아무 블록으로나 대체할 수 있습니다.

## 작업

### 흙 갈기

멀티블록 형태 설정에서 켜면, 멀티블록을 이루는 흙 블록이 괭이로 간 것처럼 경작지로 바뀝니다.

### 흙에 물 대기

입력 해치로 농사 기계에 물을 공급하면, 근처에 물을 두지 않아도 모든 경작지의 수분이 유지됩니다.

### 심기

입력 해치로 농사 기계에 심을 수 있는 아이템을 공급하면, 작업 범위 안의 알맞은 블록에 심습니다. `#extended_industrialization:farmer_plantable` 아이템 태그가 있는 아이템만 심을 수 있습니다.

### 비료 주기

비료 주기는 전기 농사 기계에서만 할 수 있습니다. 입력 해치로 사용할 수 있는 액체 비료(EMI에 표시)를 공급하면, 작업 범위 안의 식물에 뼛가루와 비슷한 효과를 줍니다. 이 효과는 선인장이나 사탕수수처럼 원래 뼛가루를 쓸 수 없는 식물에도 적용됩니다.

### 수확

다 자란 식물(완전히 익은 밀이나 나무로 자란 묘목 등)이 있고 출력 해치에 공간이 충분하면, 식물을 부수어 보관합니다.

`#extended_industrialization:farmer_voidable` 태그가 있는 아이템은 출력 해치에 보관하는 우선순위가 낮으며, 수확한 블록에서 나왔을 때 넣을 공간이 없으면 대신 버려집니다. <ItemLink id="minecraft:stick" />와 <ItemLink id="minecraft:apple" />가 그 예입니다. 따라서 출력 해치의 슬롯을 원목과 묘목으로만 잠가 두면 이런 아이템을 보관하느라 신경 쓸 필요가 없습니다.

## 증기 농사 기계

<GameScene zoom="1" interactive={true} fullWidth={true}>
    <MultiblockShape controller="extended_industrialization:steam_farmer" />
    <MultiblockShape controller="extended_industrialization:steam_farmer" useBigShape={true} x="-10" z="-10" />
</GameScene>

## 전기 농사 기계

<GameScene zoom="1" interactive={true} fullWidth={true}>
    <MultiblockShape controller="extended_industrialization:electric_farmer" />
    <MultiblockShape controller="extended_industrialization:electric_farmer" useBigShape={true} x="-12" z="-12" />
</GameScene>