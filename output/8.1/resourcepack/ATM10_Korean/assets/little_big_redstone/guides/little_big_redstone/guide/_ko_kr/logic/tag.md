---
navigation:
  title: "태그"
  icon: "tag"
  parent: little_big_redstone:logic.md
  position: 12
categories:
  - logic
item_ids:
  - little_big_redstone:tag
---

# 태그

<FloatingColumn width="100" align="right">
	### 아날로그
	태그는 입력 신호 값과 같은 출력 신호 값을 냅니다. 입력이 여러 개인 경우(예:
	임계값 > 1)에는 가장 높은 신호 값을 사용합니다.
</FloatingColumn>

<RecipeFor id="tag" />

태그를 사용하면 회로끼리 무선으로 신호를 보낼 수 있습니다. 태그에는 감지기와 송신기 두 가지 모드가 있습니다. 감지기는 신호를 받고, 송신기는 신호를 보냅니다.

<br />

태그마다 레이블을 정할 수 있습니다. 감지기가 송신기를 감지하려면 둘의 레이블이 같아야 합니다. 레이블은 **대소문자를 구분합니다**. 레이블은 필수가 아니며, 비워 두면 똑같이 레이블이 빈 태그끼리만 맞습니다.

감지기의 임계값 설정은 출력이 켜지기 위해 감지해야 하는 송신기 수입니다. 예를 들어 임계값이 2이고 레이블이 "something"인 감지기의 출력이 켜지려면, 레이블이 "something"이며 켜진 송신기가 2개 있어야 합니다.

감지기는 같은 회로에 있는 송신기도 감지할 수 있습니다.

<br />

감지기는 전역 여부도 설정할 수 있습니다. 즉, 멀티플레이 서버에서 다른 사람이 설치한 송신기까지 감지할지 정합니다. 기본적으로 감지기는 전역이 아니므로 자신의 송신기만 감지합니다.

<br />

아래는 레이블이 같은 태그 송신기와 감지기의 예시입니다. 레이블이 같고 감지기의 임계값이 1이므로, 송신기가 켜지면 감지기도 켜집니다.

<Row>
	<Column>
		<MicrochipScene color="red" marginWidth="16" includeToolbar={true}>
			<Logic name="input1" x="0" y="0" type="io" hide={true} />
			<Logic name="output1" x="32" y="0" type="tag" data="{config:{input:false,label:'something'}}" />

			<Logic name="tag2" x="64" y="0" type="tag" data="{config:{label:'something'}}" />
			<Logic name="input2" x="64" y="0" type="io" data="{config:{direction:'south'}}" hide={true} />
			<Logic name="output2" x="96" y="0" type="io" data="{config:{input:false,direction:'east',signal_strength:15}}" hide={true} />

			<Wire from="input1" fromPort="0" to="output1" toPort="0" />
			<Wire from="input2" fromPort="0" to="output2" toPort="0" />

			<RedstoneSignal step="0" direction="north" strength="15" />
			<RedstoneSignal step="0" direction="south" strength="15" />
			<RedstoneSignal step="1" direction="north" strength="0" />
			<RedstoneSignal step="1" direction="south" strength="0" />
		</MicrochipScene>
	</Column>
</Row>

아래의 두 태그는 레이블이 다릅니다. 그래서 감지기가 송신기를 감지하지 않습니다.

<Row>
	<Column>
		<MicrochipScene color="red" marginWidth="16" includeToolbar={true}>
			<Logic name="input1" x="0" y="0" type="io" hide={true} />
			<Logic name="output1" x="32" y="0" type="tag" data="{config:{input:false,label:'something'}}" />

			<Logic name="input2" x="64" y="0" type="tag" data="{config:{label:'something_else'}}" />
			<Logic name="output2" x="96" y="0" type="io" data="{config:{input:false,direction:'south',signal_strength:15}}" hide={true} />

			<Wire from="input1" fromPort="0" to="output1" toPort="0" />
			<Wire from="input2" fromPort="0" to="output2" toPort="0" />

			<RedstoneSignal step="0" direction="north" strength="15" />
			<RedstoneSignal step="1" direction="north" strength="0" />
		</MicrochipScene>
	</Column>
</Row>