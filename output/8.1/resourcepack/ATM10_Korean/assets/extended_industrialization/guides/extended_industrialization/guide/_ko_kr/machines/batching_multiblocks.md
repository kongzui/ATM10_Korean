---
navigation:
  title: "일괄 처리 멀티블록"
  icon: "processing_array"
  parent: extended_industrialization:machines.md
categories:
  - machines
item_ids:
  - extended_industrialization:large_steam_furnace
  - extended_industrialization:large_steam_macerator
  - extended_industrialization:large_electric_furnace
  - extended_industrialization:large_electric_macerator
  - extended_industrialization:processing_array
---

# 일괄 처리 멀티블록

일부 멀티블록은 같은 종류의 일반 기계처럼 작동하면서, 한 번에 처리하는 입력량에 배수를 적용합니다. 즉, 어떤 제작법을 Y개씩 일괄 처리할 수 있는 멀티블록은 한 번에 입력을 1배에서 Y배까지 소모하고, 일괄 처리량에 맞춰 결과물을 냅니다. 기계가 소모하는 EU/t에도 현재 일괄 처리 중인 수만큼 배수가 적용됩니다.

일괄 처리 멀티블록이 처리할 수 있는 수는 기계마다 다릅니다. 정확한 값은 기계 아이템의 툴팁을 확인하세요.

다른 기계와 똑같이, 한 번에 두 가지 이상의 제작법을 실행할 수는 없습니다.

## 대형 화로

대형 전기 화로의 일괄 처리량은 전기 용광로를 지을 때처럼 멀티블록에 사용한 코일에 따라 정해집니다. 코일별 화로 일괄 처리량은 해당 코일의 툴팁을 확인하세요.

<Row>
	<RecipeFor id="extended_industrialization:large_steam_furnace" />
	<RecipeFor id="extended_industrialization:large_electric_furnace" />
</Row>

<GameScene zoom="2" interactive={true} fullWidth={true}>
    <MultiblockShape controller="extended_industrialization:large_steam_furnace" />
    <MultiblockShape controller="extended_industrialization:large_electric_furnace" x="-6" y="-1" z="-6" />
</GameScene>

## 대형 분쇄기

<Row>
	<RecipeFor id="extended_industrialization:large_steam_macerator" />
	<RecipeFor id="extended_industrialization:large_electric_macerator" />
</Row>

<GameScene zoom="2" interactive={true} fullWidth={true}>
    <MultiblockShape controller="extended_industrialization:large_steam_macerator" />
    <MultiblockShape controller="extended_industrialization:large_electric_macerator" x="-6" z="-6" />
</GameScene>

## 처리 배열

처리 배열은 인터페이스에 넣은, 멀티블록이 아닌 전기 제작 기계의 제작법을 일괄 처리할 수 있습니다. 일괄 처리량은 처리 배열의 크기와 넣은 기계 수에 따라 제한됩니다.

<RecipeFor id="extended_industrialization:processing_array" />

<GameScene zoom="2" interactive={true} fullWidth={true}>
    <MultiblockShape controller="extended_industrialization:processing_array" />
    <MultiblockShape controller="extended_industrialization:processing_array" useBigShape={true} x="-6" z="-8" />
</GameScene>