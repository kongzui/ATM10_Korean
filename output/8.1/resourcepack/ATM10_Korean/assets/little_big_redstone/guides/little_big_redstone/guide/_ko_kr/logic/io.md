---
navigation:
  title: "I/O 포트"
  icon: "io"
  parent: little_big_redstone:logic.md
  position: 10
categories:
  - logic
item_ids:
  - little_big_redstone:io
---

# I/O 포트

<FloatingColumn width="100" align="right">
	### 아날로그
	I/O 포트는 입력 신호 값과 같은 출력 신호 값을 냅니다.
</FloatingColumn>

<RecipeFor id="io" />

I/O 포트는 회로에 레드스톤 신호를 입력하거나 회로 밖으로 출력하는 통로입니다. 회로에 I/O 포트를 놓으면 마이크로칩 블록 옆면에 레드스톤 신호를 받거나 내보낼 수 있는 레드스톤 면이 표시됩니다.

<br />

각 I/O 포트는 연결할 방향이 있습니다. <Color color="#4CFF00">북쪽</Color>, <Color color="#0094FF">남쪽</Color>, <Color color="#FF0000">동쪽</Color>, <Color color="#FF6A00">서쪽</Color>, <Color color="#FFFFFF">위쪽</Color>, <Color color="#FFD800">아래쪽</Color>입니다. 방향의 색은 웅크린 채 마이크로칩 옆면을 바라보면 확인할 수 있습니다.

**참고:** 한 방향은 입력과 출력 중 하나로만 작동합니다. 같은 면에 입력 포트와 출력 포트를 함께 놓으면 두 포트 모두 작동하지 않고 경고 표시가 나타납니다.

<br />

I/O 포트의 신호 세기도 설정할 수 있습니다. 포트가 입력 모드일 때는 들어온 레드스톤 신호가 설정값 이상이어야 포트의 출력이 켜집니다. 포트가 출력 모드일 때는 입력 포트에 켜짐 신호가 들어오면 설정한 신호 세기의 레드스톤 신호를 내보냅니다.

<Row>
	<Column>
		<MicrochipScene color="red" marginWidth="16" includeToolbar={true}>
			<Logic name="input" x="0" y="0" type="io" />
			<Logic name="output" x="32" y="0" type="io" data="{config:{input:false,direction:'south',signal_strength:15}}" hide={true} />

			<Wire from="input" fromPort="0" to="output" toPort="0" />
		</MicrochipScene>
	</Column>
	
	<Column>
		<MicrochipScene color="red" marginWidth="16" includeToolbar={true}>
			<Logic name="input" x="0" y="0" type="io" hide={true} />
			<Logic name="output" x="32" y="0" type="io" data="{config:{input:false,direction:'south',signal_strength:15}}" />
		
			<Wire from="input" fromPort="0" to="output" toPort="0" />
		</MicrochipScene>
	</Column>
</Row>