---
navigation:
  title: "판독기"
  icon: "reader"
  parent: little_big_redstone:logic.md
  position: 11
categories:
  - logic
item_ids:
  - little_big_redstone:reader
---

# 판독기

<FloatingColumn width="100" align="right">
	### 아날로그
	비교기 모드의 판독기는 블록이 비교기에 내보내는 아날로그 신호 세기와 같은 출력값을 냅니다. 그 밖의 모드에서 판독기의 출력값은 0(꺼짐) 또는 1(켜짐)뿐입니다.
</FloatingColumn>

<RecipeFor id="reader" />

판독기는 회로 안쪽 입력이 없는 논리 부품입니다. 대신 설정한 방향에서 마이크로칩에 바로 인접한 컨테이너의 채움 정도에 따라 신호를 출력합니다.

판독기가 읽을 수 있는 컨테이너는 아이템 컨테이너(상자, 통, 화로 등), 유체 컨테이너(모드 유체 탱크), 에너지 컨테이너(배터리 같은 모드 FE 컨테이너)입니다. 기본적으로 아이템 채움 정도를 읽으며, 논리 부품 설정 메뉴에서 바꿀 수 있습니다.

컨테이너 내용물이 특정 임계값에 이르면 판독기의 출력이 켜지도록 설정할 수 있습니다. 임계값은 백분율이나 고정값으로 정합니다. 백분율을 쓰려면 값 끝에 %를 붙이면 됩니다.

아래는 상자가 50% 이상 차면 판독기로 레드스톤 조명을 켜는 예시입니다.

<PaddedBox left="5" top="5">
	<Row>
		<Column>
			<PaddedBox top="4">
				<GameScene zoom="2" padding="0">
					<Block id="minecraft:chest" />
					<BlockAnnotation>
						상자가 50% 이상 찬 상태
					</BlockAnnotation>
					<Block id="red_microchip" x="-1" />
					<Block id="minecraft:redstone_lamp" x="-2" p:lit="true" />
					<IsometricCamera yaw="200" pitch="30" />
				</GameScene>
			</PaddedBox>
		</Column>
	
		<Column>
			<MicrochipScene color="red" padding="0" marginWidth="16">
				<Logic name="reader" x="0" y="0" type="reader" data="{config:{direction:'west'}}" />
				<Logic name="output" x="32" y="0" type="io" data="{config:{direction:'east',input:false,signal_strength:15}}" />
	
				<Wire from="reader" fromPort="0" to="output" toPort="0" powered="1" />
			</MicrochipScene>
		</Column>
	</Row>
	
	<Row>
		<Column>
			<PaddedBox top="4">
				<GameScene zoom="2" padding="0">
					<Block id="minecraft:chest" />
					<BlockAnnotation>
						상자가 50% 미만인 상태
					</BlockAnnotation>
					<Block id="red_microchip" x="-1" />
					<Block id="minecraft:redstone_lamp" x="-2" p:lit="false" />
					<IsometricCamera yaw="200" pitch="30" />
				</GameScene>
			</PaddedBox>
		</Column>
	
		<Column>
			<MicrochipScene color="red" padding="0" marginWidth="16">
				<Logic name="reader" x="0" y="0" type="reader" data="{config:{direction:'west'}}" />
				<Logic name="output" x="32" y="0" type="io" data="{config:{direction:'east',input:false,signal_strength:15}}" />
	
				<Wire from="reader" fromPort="0" to="output" toPort="0" />
			</MicrochipScene>
		</Column>
	</Row>
</PaddedBox>