---
navigation:
  title: "레드스톤 비트"
  icon: "redstone_bit"
  position: 2
item_ids:
  - little_big_redstone:redstone_bit
---

# 레드스톤 비트

<FloatingColumn align="right">
	<PaddedBox left="5">
		<RecipeFor id="redstone_bit" />
	</PaddedBox>
</FloatingColumn>

<FloatingColumn>
	<ItemImage id="redstone_bit" scale="2" />
</FloatingColumn>

레드스톤 비트는 포트를 잇는 전선을 만드는 데 사용합니다. 포트는 [논리](logic/introduction.md) 부품 옆면에 튀어나온 삼각형 부분입니다. 출력 포트는 항상 논리 부품의 오른쪽에, 입력 포트는 항상 왼쪽에 있습니다.

입력 포트마다 전선을 정확히 하나만 연결할 수 있습니다. 출력 포트에서 뽑을 수 있는 전선 수에는 제한이 없습니다. 여러 전선을 입력 포트 하나로 모아야 한다면 [OR 게이트](logic/or_gate.md)를 사용하세요.

레드스톤 비트는 일반 레드스톤 가루처럼 작동하며, 신호 세기는 0에서 15까지입니다. 신호 세기가 0이면 전선이 꺼진 상태이고, 1 이상이면 켜진 상태입니다.

### 전선 다루기

출력 포트를 좌클릭한 뒤 원하는 입력 포트를 좌클릭하면 전선이 만들어집니다. 들고 있는 전선은 우클릭해 취소할 수 있습니다. 이미 놓은 전선은 좌클릭해 다시 집을 수 있습니다.

전선 하나에는 레드스톤 비트가 정확히 하나 들며, 전선을 입력 포트에 연결해야 비트가 소모됩니다.