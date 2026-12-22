---
navigation:
  title: "시퀀서"
  icon: "sequencer"
  parent: little_big_redstone:logic.md
  position: 19
categories:
  - logic
item_ids:
  - little_big_redstone:sequencer
---

# 시퀀서

<FloatingColumn width="100" align="right">
	### 아날로그
	시퀀서는 입력 신호 값과 같은 출력 신호 값을 냅니다. 시퀀서는 입력이 항상 켜져 있지 않아도 출력이 켜질 수 있습니다. 이때는 출력을 켜게 만든 켜짐 입력의 값을 출력에 사용합니다.
</FloatingColumn>

<Row>
	<Column>
		<RecipeFor id="sequencer" />
	</Column>

	<Column>
		<GameScene zoom="1.48" padding="3" interactive={true}>
			<ImportStructure src="../assets/structures/sequencer.snbt" />
			<BoxAnnotation min="2 1 0" max="3 1.5 1" color="#FFFFFF">
				시퀀서는 레드스톤 중계기보다 훨씬 유연하지만 개념은 비슷합니다.
			</BoxAnnotation>
			<IsometricCamera yaw="150" pitch="30" />
		</GameScene>
	</Column>
</Row>

> **참고:** 마인크래프트에서는 현실 시간으로 초당 20틱이 흐릅니다.

시퀀서는 신호를 정밀하게 지연하는 논리 부품입니다.

모드는 약함, 강함, 카운터 세 가지입니다(자세한 내용은 아래 항목을 참고하세요). 시퀀서에는 0부터 설정한 지연값(기본 20)까지 세는 내부 카운터가 있습니다. 선택한 모드에 따라 카운터가 증가하고 감소하는 방식이 다릅니다. 카운터가 최댓값이면 출력이 켜지고, 그렇지 않으면 꺼집니다.

시퀀서의 내부 카운터가 최댓값에 이르면 0으로 초기화되도록 설정할 수 있습니다. 이때는 정확히 1틱 동안 켜짐 신호를 출력합니다.

<MicrochipScene color="red" includeToolbar={true}>
	<Logic name="input" x="0" y="0" type="io" hide={true} />
	<Logic name="sequencer" x="32" y="0" type="sequencer" data="{config:{delay:30,auto_reset:true}}" />
	<Logic name="output" x="80" y="0" type="io" data="{config:{input:false,direction:'south',signal_strength:15}}" hide={true} />

	<Wire from="input" fromPort="0" to="sequencer" toPort="0" />
	<Wire from="sequencer" fromPort="0" to="output" toPort="0" />

	<RedstoneSignal direction="north" strength="15" />
</MicrochipScene>

시퀀서에 두 번째 입력 포트를 추가할 수도 있습니다. 두 번째 입력 포트가 켜지면 시퀀서의 내부 카운터가 0으로 초기화됩니다.

<MicrochipScene color="red" includeToolbar={true}>
	<Logic name="input1" x="0" y="12" type="io" data="{config:{direction:'east'}}" hide={true} />
	<Logic name="input2" x="0" y="20" type="io" data="{config:{direction:'west'}}" hide={true} />
	<Logic name="sequencer" x="32" y="16" type="sequencer" data="{config:{delay:50,reset_port:true}}" />
	<Logic name="output" x="80" y="16" type="io" data="{config:{input:false,direction:'south',signal_strength:15}}" hide={true} />

	<Wire from="input1" fromPort="0" to="sequencer" toPort="0" />
	<Wire from="input2" fromPort="0" to="sequencer" toPort="1" />
	<Wire from="sequencer" fromPort="0" to="output" toPort="0" />

	<RedstoneSignal step="0" direction="east" strength="15" />
	<RedstoneSignal step="1" direction="east" strength="0" />
	<RedstoneSignal step="2" direction="east" strength="0" />
	<RedstoneSignal step="3" direction="west" strength="15" />
	<RedstoneSignal step="4" direction="west" strength="0" />
</MicrochipScene>

<br />

### 약함 모드

시퀀서의 첫 번째 입력 포트에 켜짐 신호가 들어오면, 신호의 지속 시간과 상관없이 설정한 지연값에 이를 때까지 카운터가 증가합니다. 신호를 정해진 시간만큼 지연하기만 하면 될 때 이 모드를 사용하세요.

아래는 100틱(5초) 지연 후 완료되면 자동으로 초기화되도록 설정한 시퀀서의 예시입니다. 입력 신호는 꽤 짧지만, 입력이 계속 켜져 있는지와 상관없이 시퀀서는 계속 증가합니다.

<MicrochipScene color="red" includeToolbar={true}>
	<Logic name="input" x="0" y="0" type="io" hide={true} />
	<Logic name="sequencer" x="32" y="0" type="sequencer" data="{config:{delay:100,auto_reset:true}}" />
	<Logic name="output" x="80" y="0" type="io" data="{config:{input:false,direction:'south',signal_strength:15}}" hide={true} />

	<Wire from="input" fromPort="0" to="sequencer" toPort="0" />
	<Wire from="sequencer" fromPort="0" to="output" toPort="0" />

	<RedstoneSignal step="0" direction="north" strength="15" />
	<RedstoneSignal step="1" direction="north" strength="0" />
	<RedstoneSignal step="2" direction="north" strength="0" />
	<RedstoneSignal step="3" direction="north" strength="0" />
</MicrochipScene>

<br />

### 강함 모드

시퀀서의 첫 번째 입력 포트에 켜짐 신호가 들어오는 동안 카운터가 증가합니다. 신호가 끊기면 카운터가 감소합니다.

아래는 100틱(5초) 지연으로 설정한 시퀀서의 예시입니다.

이 예시에서는 켜짐 신호가 충분히 길어 시퀀서가 켜짐 상태에 이른 뒤, 같은 시간 동안 신호가 꺼져 원래 상태로 돌아옵니다.

<MicrochipScene color="red" includeToolbar={true}>
	<Logic name="input" x="0" y="0" type="io" hide={true} />
	<Logic name="sequencer" x="32" y="0" type="sequencer" data="{config:{delay:100,mode:'strong'}}" />
	<Logic name="output" x="80" y="0" type="io" data="{config:{input:false,direction:'south',signal_strength:15}}" hide={true} />

	<Wire from="input" fromPort="0" to="sequencer" toPort="0" />
	<Wire from="sequencer" fromPort="0" to="output" toPort="0" />

	<RedstoneSignal step="0" direction="north" strength="15" />
	<RedstoneSignal step="1" direction="north" strength="15" />
	<RedstoneSignal step="2" direction="north" strength="15" />
	<RedstoneSignal step="3" direction="north" strength="15" />
	<RedstoneSignal step="4" direction="north" strength="0" />
	<RedstoneSignal step="5" direction="north" strength="0" />
	<RedstoneSignal step="6" direction="north" strength="0" />
	<RedstoneSignal step="7" direction="north" strength="0" />
</MicrochipScene>

이 예시에서는 켜짐 신호가 시퀀서가 절반쯤 진행할 만큼만 이어집니다. 그 뒤 입력 신호가 꺼지면서 카운터가 원래 상태까지 감소합니다. 그래서 완료 상태에 이르지 못해 출력은 항상 꺼져 있습니다.

<MicrochipScene color="red" includeToolbar={true}>
	<Logic name="input" x="0" y="0" type="io" hide={true} />
	<Logic name="sequencer" x="32" y="0" type="sequencer" data="{config:{delay:100,mode:'strong'}}" />
	<Logic name="output" x="80" y="0" type="io" data="{config:{input:false,direction:'south',signal_strength:15}}" hide={true} />

	<Wire from="input" fromPort="0" to="sequencer" toPort="0" />
	<Wire from="sequencer" fromPort="0" to="output" toPort="0" />

	<RedstoneSignal step="0" direction="north" strength="15" />
	<RedstoneSignal step="1" direction="north" strength="15" />
	<RedstoneSignal step="2" direction="north" strength="0" />
	<RedstoneSignal step="3" direction="north" strength="0" />
</MicrochipScene>

<br />

### 카운터 모드

시퀀서의 첫 번째 입력 포트에 켜짐 신호가 들어오는 동안 카운터가 증가합니다. 이 모드에서는 자동 초기화 설정이나 초기화 포트로 초기화해야만 카운터가 내려갑니다.

아래는 100틱(5초) 지연 후 완료되면 자동으로 초기화되도록 설정한 시퀀서의 예시입니다. 입력이 자주 켜졌다 꺼지지만, 입력이 꺼져 있어도 시퀀서는 감소하지 않습니다.

<MicrochipScene color="red" includeToolbar={true}>
	<Logic name="input" x="0" y="0" type="io" hide={true} />
	<Logic name="sequencer" x="32" y="0" type="sequencer" data="{config:{delay:100,mode:'counter',auto_reset:true}}" />
	<Logic name="output" x="80" y="0" type="io" data="{config:{input:false,direction:'south',signal_strength:15}}" hide={true} />

	<Wire from="input" fromPort="0" to="sequencer" toPort="0" />
	<Wire from="sequencer" fromPort="0" to="output" toPort="0" />

	<RedstoneSignal step="0" direction="north" strength="15" />
	<RedstoneSignal step="1" direction="north" strength="0" />
</MicrochipScene>

아래는 5틱 지연 후 완료되면 자동으로 초기화되도록 설정한 시퀀서의 예시입니다. 입력 신호가 한 틱보다 길어지지 않도록 [펄스 조절기](pulse_throttler.md)로 조절합니다. 이렇게 하면 켜짐 입력을 따로 5번 받았을 때 시퀀서가 한 틱 동안만 출력 신호를 냅니다.

<MicrochipScene color="red" includeToolbar={true}>
	<Logic name="input" x="0" y="0" type="io" hide={true} />
	<Logic name="pulse_throttler" x="32" y="0" type="pulse_throttler" />
	<Logic name="sequencer" x="64" y="0" type="sequencer" data="{config:{delay:5,mode:'counter',auto_reset:true}}" />
	<Logic name="output" x="112" y="0" type="io" data="{config:{input:false,direction:'south',signal_strength:15}}" hide={true} />

	<Wire from="input" fromPort="0" to="pulse_throttler" toPort="0" />
	<Wire from="pulse_throttler" fromPort="0" to="sequencer" toPort="0" />
	<Wire from="sequencer" fromPort="0" to="output" toPort="0" />

	<RedstoneSignal step="0" direction="north" strength="15" />
	<RedstoneSignal step="1" direction="north" strength="0" />
</MicrochipScene>