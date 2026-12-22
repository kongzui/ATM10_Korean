---
navigation:
  title: "AND 게이트"
  icon: "and_gate"
  parent: little_big_redstone:logic.md
  position: 14
categories:
  - logic
item_ids:
  - little_big_redstone:and_gate
---

# AND 게이트

<FloatingColumn width="100" align="right">
	### 아날로그
	AND 게이트는 입력 신호 중 가장 큰 값과 같은 출력 신호를 냅니다.

	### 진리표
	<TruthTable inputs="2">
		<TruthState input="0,0" output="0" />
		<TruthState input="0,1" output="0" />
		<TruthState input="1,0" output="0" />
		<TruthState input="1,1" output="1" />
	</TruthTable>
	*진리표에 관한 자세한 설명은 [여기](introduction.md)를 참고하세요.*
</FloatingColumn>

<Row>
	<Column>
		<RecipeFor id="and_gate" />
	</Column>

	<Column>
		<GameScene zoom="1.48" padding="3" interactive={true}>
			<ImportStructure src="../assets/structures/and_gate.snbt" />
			<IsometricCamera yaw="150" pitch="30" />
		</GameScene>
	</Column>
</Row>

AND 게이트는 모든 입력이 켜져야 출력이 켜지는 논리 부품입니다. [NAND 게이트](nand_gate.md)와 반대로 작동합니다.

AND 게이트의 입력은 2개에서 10개까지 설정할 수 있습니다.

<Row>
	<Column>
		<MicrochipScene color="red" includeToolbar={true}>
			<Logic name="a" x="0" y="4" type="io" data="{config:{direction:'east'}}" hide={true} />
			<Logic name="b" x="16" y="12" type="io" data="{config:{direction:'west'}}" hide={true} />
			<Logic name="and" x="48" y="8" type="and_gate" />
			<Logic name="output" x="80" y="8" type="io" data="{config:{input:false,signal_strength:15}}" hide={true} />

			<Wire from="a" fromPort="0" to="and" toPort="0" />
			<Wire from="b" fromPort="0" to="and" toPort="1" />
			<Wire from="and" fromPort="0" to="output" toPort="0" />

			<RedstoneSignal step="0" direction="east" strength="0" />
			<RedstoneSignal step="0" direction="west" strength="0" />

			<RedstoneSignal step="1" direction="east" strength="0" />
			<RedstoneSignal step="1" direction="west" strength="15" />

			<RedstoneSignal step="2" direction="east" strength="15" />
			<RedstoneSignal step="2" direction="west" strength="0" />

			<RedstoneSignal step="3" direction="east" strength="15" />
			<RedstoneSignal step="3" direction="west" strength="15" />
		</MicrochipScene>
	</Column>

	<Column>
        <MicrochipScene color="red" includeToolbar={true}>
            <Logic name="a" x="0" y="12" type="io" data="{config:{direction:'north'}}" hide={true} />
            <Logic name="b" x="0" y="20" type="io" data="{config:{direction:'south'}}" hide={true} />
            <Logic name="c" x="0" y="28" type="io" data="{config:{direction:'east'}}" hide={true} />
            <Logic name="d" x="0" y="36" type="io" data="{config:{direction:'west'}}" hide={true} />
            <Logic name="and" x="32" y="16" type="and_gate" data="{config:{input_count:4}}" />
            <Logic name="output" x="64" y="24" type="io" data="{config:{direction:'up',input:false,signal_strength:15}}" hide={true} />

            <Wire from="a" fromPort="0" to="and" toPort="0" />
            <Wire from="b" fromPort="0" to="and" toPort="1" />
            <Wire from="c" fromPort="0" to="and" toPort="2" />
            <Wire from="d" fromPort="0" to="and" toPort="3" />
            <Wire from="and" fromPort="0" to="output" toPort="0" />

            <RedstoneSignal step="0" direction="north" strength="0" />
            <RedstoneSignal step="0" direction="south" strength="0" />
            <RedstoneSignal step="0" direction="east" strength="0" />
            <RedstoneSignal step="0" direction="west" strength="0" />

            <RedstoneSignal step="1" direction="north" strength="15" />
            <RedstoneSignal step="1" direction="south" strength="0" />
            <RedstoneSignal step="1" direction="east" strength="0" />
            <RedstoneSignal step="1" direction="west" strength="0" />

            <RedstoneSignal step="2" direction="north" strength="0" />
            <RedstoneSignal step="2" direction="south" strength="15" />
            <RedstoneSignal step="2" direction="east" strength="0" />
            <RedstoneSignal step="2" direction="west" strength="0" />

            <RedstoneSignal step="3" direction="north" strength="0" />
            <RedstoneSignal step="3" direction="south" strength="0" />
            <RedstoneSignal step="3" direction="east" strength="15" />
            <RedstoneSignal step="3" direction="west" strength="0" />

            <RedstoneSignal step="4" direction="north" strength="0" />
            <RedstoneSignal step="4" direction="south" strength="0" />
            <RedstoneSignal step="4" direction="east" strength="0" />
            <RedstoneSignal step="4" direction="west" strength="15" />

            <RedstoneSignal step="5" direction="north" strength="0" />
            <RedstoneSignal step="5" direction="south" strength="15" />
            <RedstoneSignal step="5" direction="east" strength="0" />
            <RedstoneSignal step="5" direction="west" strength="15" />

            <RedstoneSignal step="6" direction="north" strength="15" />
            <RedstoneSignal step="6" direction="south" strength="0" />
            <RedstoneSignal step="6" direction="east" strength="15" />
            <RedstoneSignal step="6" direction="west" strength="0" />

            <RedstoneSignal step="7" direction="north" strength="15" />
            <RedstoneSignal step="7" direction="south" strength="15" />
            <RedstoneSignal step="7" direction="east" strength="15" />
            <RedstoneSignal step="7" direction="west" strength="15" />
        </MicrochipScene>
    </Column>
</Row>