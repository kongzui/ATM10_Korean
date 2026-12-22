---
navigation:
  title: "마이크로칩"
  icon: "red_microchip"
  position: 1
item_ids:
  - little_big_redstone:white_microchip
  - little_big_redstone:light_gray_microchip
  - little_big_redstone:gray_microchip
  - little_big_redstone:black_microchip
  - little_big_redstone:brown_microchip
  - little_big_redstone:red_microchip
  - little_big_redstone:orange_microchip
  - little_big_redstone:yellow_microchip
  - little_big_redstone:lime_microchip
  - little_big_redstone:green_microchip
  - little_big_redstone:cyan_microchip
  - little_big_redstone:light_blue_microchip
  - little_big_redstone:blue_microchip
  - little_big_redstone:purple_microchip
  - little_big_redstone:magenta_microchip
  - little_big_redstone:pink_microchip
---

# 마이크로칩

<FloatingColumn align="right">
	<PaddedBox left="5">
		<RecipeFor id="red_microchip" />
	</PaddedBox>
</FloatingColumn>

<FloatingColumn>
	<PaddedBox left="5" right="10" bottom="5">
		<GameScene zoom="1.5" padding="0" background="transparent">
			<ImportStructure src="assets/structures/microchips.snbt" />
			<IsometricCamera yaw="135" pitch="30" />
		</GameScene>
	</PaddedBox>
</FloatingColumn>

마이크로칩은 안에 [논리](logic/introduction.md) 부품을 넣어 복잡한 장치를 만들 수 있는 블록입니다. 논리 부품 사이에 [전선](redstone_bits.md)을 놓으면 한 부품의 신호를 다른 부품으로 전달할 수 있습니다.

마이크로칩 메뉴에서는 마우스 휠로 확대하고 축소할 수 있습니다. 좌클릭한 채 드래그하면 회로를 보는 위치가 이동합니다.

### 방향

월드에서 입력을 받거나 월드로 출력하는 논리 부품을 사용할 때는 사용할 방향을 정해야 합니다. 마이크로칩은 동서남북 방향을 사용합니다. 즉 <Color color="#4CFF00">북쪽</Color>, <Color color="#0094FF">남쪽</Color>, <Color color="#FF0000">동쪽</Color>, <Color color="#FF6A00">서쪽</Color>과 <Color color="#FFFFFF">위쪽</Color>, <Color color="#FFD800">아래쪽</Color>입니다. 방향의 색은 웅크리기 키(**<KeyBind id="key.sneak" />**)를 누른 채 마이크로칩 옆면을 바라보면 확인할 수 있습니다.

### 색상

마이크로칩은 기본 염료 16색으로 염색할 수 있으며, 메뉴에도 그 색이 반영됩니다. 논리 부품은 마이크로칩과 따로 염색할 수 있지만, 기본적으로는 설치한 마이크로칩의 색을 따릅니다. 논리 부품은 평소처럼 제작 칸에서 염색하거나, 메뉴에서 염료를 든 채 부품을 우클릭해 염색할 수 있습니다.

마찬가지로 물 양동이나 눈덩이로 논리 부품의 색을 지울 수 있습니다. 눈덩이는 소모되지만 물 양동이는 소모되지 않습니다.