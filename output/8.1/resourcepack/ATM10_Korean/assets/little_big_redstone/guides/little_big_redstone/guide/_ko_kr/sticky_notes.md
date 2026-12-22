---
navigation:
  title: "점착 메모지"
  icon: "red_sticky_note"
  position: 5
item_ids:
  - little_big_redstone:white_sticky_note
  - little_big_redstone:light_gray_sticky_note
  - little_big_redstone:gray_sticky_note
  - little_big_redstone:black_sticky_note
  - little_big_redstone:brown_sticky_note
  - little_big_redstone:red_sticky_note
  - little_big_redstone:orange_sticky_note
  - little_big_redstone:yellow_sticky_note
  - little_big_redstone:lime_sticky_note
  - little_big_redstone:green_sticky_note
  - little_big_redstone:cyan_sticky_note
  - little_big_redstone:light_blue_sticky_note
  - little_big_redstone:blue_sticky_note
  - little_big_redstone:purple_sticky_note
  - little_big_redstone:magenta_sticky_note
  - little_big_redstone:pink_sticky_note
---

# 점착 메모지

<FloatingColumn align="right">
	<PaddedBox left="5">
		<RecipeFor id="red_sticky_note" />
	</PaddedBox>
</FloatingColumn>

<FloatingColumn>
	<PaddedBox left="5" right="10" bottom="5">
		<Row gap="1">
			<ItemImage id="red_sticky_note" />
			<ItemImage id="orange_sticky_note" />
			<ItemImage id="yellow_sticky_note" />
			<ItemImage id="lime_sticky_note" />
		</Row>
		<Row gap="1">
			<ItemImage id="green_sticky_note" />
			<ItemImage id="cyan_sticky_note" />
			<ItemImage id="light_blue_sticky_note" />
			<ItemImage id="blue_sticky_note" />
		</Row>
		<Row gap="1">
			<ItemImage id="purple_sticky_note" />
			<ItemImage id="magenta_sticky_note" />
			<ItemImage id="pink_sticky_note" />
			<ItemImage id="brown_sticky_note" />
		</Row>
		<Row gap="1">
			<ItemImage id="white_sticky_note" />
			<ItemImage id="light_gray_sticky_note" />
			<ItemImage id="gray_sticky_note" />
			<ItemImage id="black_sticky_note" />
		</Row>

		<PaddedBox left="2" top="10">
			<GameScene zoom="3.3" padding="0" background="transparent">
				<Entity id="little_big_redstone:sticky_note" x="0.75" y="0.75" z="0.96875" rotationY="180" rotationX="0" data="{StickyNote:' ',TextColor:15,Color:14,Facing:0,AttachedFace:2,Quadrant:0}" />
				<Entity id="little_big_redstone:sticky_note" x="0.25" y="0.75" z="0.96875" rotationY="180" rotationX="0" data="{StickyNote:'',Color:1,Facing:0,AttachedFace:2,Quadrant:1}" />
				<Entity id="little_big_redstone:sticky_note" x="-0.75" y="0.75" z="0.96875" rotationY="180" rotationX="0" data="{StickyNote:'',Color:4,Facing:0,AttachedFace:2,Quadrant:0}" />
				<Entity id="little_big_redstone:sticky_note" x="-0.25" y="0.75" z="0.96875" rotationY="180" rotationX="0" data="{StickyNote:'',Color:5,Facing:0,AttachedFace:2,Quadrant:1}" />

				<Entity id="little_big_redstone:sticky_note" x="0.75" y="0.25" z="0.96875" rotationY="180" rotationX="0" data="{StickyNote:'',Color:13,Facing:0,AttachedFace:2,Quadrant:2}" />
				<Entity id="little_big_redstone:sticky_note" x="0.25" y="0.25" z="0.96875" rotationY="180" rotationX="0" data="{StickyNote:' ',TextColor:15,Color:9,Facing:0,AttachedFace:2,Quadrant:3}" />
				<Entity id="little_big_redstone:sticky_note" x="-0.75" y="0.25" z="0.96875" rotationY="180" rotationX="0" data="{StickyNote:'',Color:3,Facing:0,AttachedFace:2,Quadrant:2}" />
				<Entity id="little_big_redstone:sticky_note" x="-0.25" y="0.25" z="0.96875" rotationY="180" rotationX="0" data="{StickyNote:'',Color:11,Facing:0,AttachedFace:2,Quadrant:3}" />
	
				<Entity id="little_big_redstone:sticky_note" x="0.75" y="-0.75" z="0.96875" rotationY="180" rotationX="0" data="{StickyNote:'',Color:10,Facing:0,AttachedFace:2,Quadrant:0}" />
				<Entity id="little_big_redstone:sticky_note" x="0.25" y="-0.75" z="0.96875" rotationY="180" rotationX="0" data="{StickyNote:'',Color:2,Facing:0,AttachedFace:2,Quadrant:1}" />
				<Entity id="little_big_redstone:sticky_note" x="-0.75" y="-0.75" z="0.96875" rotationY="180" rotationX="0" data="{StickyNote:' ',TextColor:15,Color:6,Facing:0,AttachedFace:2,Quadrant:0}" />
				<Entity id="little_big_redstone:sticky_note" x="-0.25" y="-0.75" z="0.96875" rotationY="180" rotationX="0" data="{StickyNote:'',Color:12,Facing:0,AttachedFace:2,Quadrant:1}" />
	
				<Entity id="little_big_redstone:sticky_note" x="0.75" y="-0.25" z="0.96875" rotationY="180" rotationX="0" data="{StickyNote:'',Color:0,Facing:0,AttachedFace:2,Quadrant:2}" />
				<Entity id="little_big_redstone:sticky_note" x="0.25" y="-0.25" z="0.96875" rotationY="180" rotationX="0" data="{StickyNote:'',Color:8,Facing:0,AttachedFace:2,Quadrant:3}" />
				<Entity id="little_big_redstone:sticky_note" x="-0.75" y="-0.25" z="0.96875" rotationY="180" rotationX="0" data="{StickyNote:'',Color:7,Facing:0,AttachedFace:2,Quadrant:2}" />
				<Entity id="little_big_redstone:sticky_note" x="-0.25" y="-0.25" z="0.96875" rotationY="180" rotationX="0" data="{StickyNote:' ',TextColor:0,Color:15,Facing:0,AttachedFace:2,Quadrant:3}" />
	
				<IsometricCamera yaw="180" pitch="0" />
			</GameScene>
		</PaddedBox>
	</PaddedBox>
</FloatingColumn>

점착 메모지는 아이템 액자처럼 월드에 붙일 수 있는 아이템입니다. 블록의 각 면에는 색상과 회전 방향을 자유롭게 조합해 점착 메모지를 4장 붙일 수 있습니다.

점착 메모지는 [논리](logic/introduction.md) 부품을 놓는 것과 같은 방법으로 [마이크로칩](microchips.md) 안에도 붙일 수 있습니다. 이를 활용해 논리 회로를 더 깔끔하게 정리할 수 있습니다. 마이크로칩 안에 붙인 점착 메모지는 우클릭해 편집합니다.

### 읽기 / 편집

점착 메모지의 글을 보려면 점착 메모지에 사용 키(**<KeyBind id="key.use" />**)를 누르세요. 점착 메모지를 연 뒤 편집 버튼을 누르면 글을 고칠 수 있습니다. 점착 메모지에 **<KeyBind id="key.sneak" />** 키와 **<KeyBind id="key.use" />** 키를 함께 누르면 편집 메뉴가 바로 열립니다. 점착 메모지는 부수고 다시 붙여도 글과 색상이 유지됩니다.

월드의 점착 메모지에는 글을 적었을 때만 글줄이 표시됩니다.

점착 메모지는 표지판처럼 벌집 조각으로 봉인할 수 있습니다. 봉인한 점착 메모지는 더 이상 편집할 수 없습니다. 점착 메모지를 벌집 조각과 함께 조합하거나, 월드에 붙인 점착 메모지에 벌집 조각을 들고 **<KeyBind id="key.sneak" />** 키와 **<KeyBind id="key.use" />** 키를 함께 누르면 됩니다.

### 마크다운

점착 메모지에 적는 글은 기본 마크다운 기능을 지원합니다:

\**기울임*\*, \*\***굵게**\*\*, \_\_<Underlined>밑줄</Underlined>\_\_, \~\~~취소선~\~\~

점착 메모지에는 자리표시자 형식으로 논리 부품 기호도 넣을 수 있습니다. 표시하려는 논리 부품의 ID를 부등호 기호로 감싸 적으면 됩니다. 예: \<io\> \<not_gate\> \<and_gate\>

줄을 하이픈(\-)이나 별표(\*)와 공백 한 칸으로 시작하면 글머리 기호 목록을 만들 수 있습니다. 줄 앞에 공백을 원하는 만큼 넣으면 들여쓴 목록 항목이 됩니다. 글머리 기호와 공백 뒤에 \[ \] 또는 \[x\]를 적으면 체크 상자가 생깁니다. 예:

\- 일반 목록 항목.

\- \[ \] 체크하지 않은 상자 항목.

\- \[x\] 체크한 상자 항목.

### 색상

염료를 들고 **<KeyBind id="key.sneak" />** 키와 **<KeyBind id="key.use" />** 키를 함께 누르면 점착 메모지의 글에 색을 입힐 수 있습니다.

마찬가지로 물 양동이나 눈덩이로 논리 부품의 색을 지울 수 있습니다. 눈덩이는 소모되지만 물 양동이는 소모되지 않습니다.

글 색상은 월드와 보기·편집 메뉴 모두에 적용됩니다.

### 아이템 표시

월드에서 사용 키(**<KeyBind id="key.use" />**)로 점착 메모지에 아이템을 올릴 수 있습니다. 그러면 글줄 대신 아이템이 점착 메모지에 표시됩니다. 아이템에는 메모지의 글 색과 같은 색조가 입혀집니다. 단, 글 색이 그 메모지 색상의 기본값이면 색조를 입히지 않습니다.

### 메모판

메모판은 월드의 메모지를 바라볼 때 화면 어디에 보일지 옮기고, 내가 만든 메모지를 화면에 고정하는 메뉴입니다! "메모판 열기" 단축키(**<KeyBind id="key.little_big_redstone.open_note_board" />**)로 메모판을 여세요. 그런 다음 인벤토리에 있는 점착 메모지를 메뉴의 원하는 곳에 놓을 수 있습니다. 메모판에 고정한 메모지는 **우클릭**으로 편집할 수도 있습니다. 커서에 든 메모지는 마우스 휠로 크기를 조절할 수 있습니다. 메모판의 메모지는 월드별, 플레이어별로 저장됩니다. 죽어도 메모판에서 사라지지 않습니다.