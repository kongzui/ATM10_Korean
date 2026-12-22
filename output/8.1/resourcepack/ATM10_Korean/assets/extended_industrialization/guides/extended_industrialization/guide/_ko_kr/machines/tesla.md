---
navigation:
  title: "테슬라"
  icon: "tesla_coil"
  parent: extended_industrialization:machines.md
categories:
  - machines
item_ids:
  - extended_industrialization:tesla_calibrator
  - extended_industrialization:tesla_handheld_receiver
  - extended_industrialization:tesla_interdimensional_upgrade
  - extended_industrialization:tesla_coil
  - extended_industrialization:tesla_receiver
  - extended_industrialization:lv_tesla_receiver_hatch
  - extended_industrialization:mv_tesla_receiver_hatch
  - extended_industrialization:hv_tesla_receiver_hatch
  - extended_industrialization:ev_tesla_receiver_hatch
  - extended_industrialization:superconductor_tesla_receiver_hatch
  - extended_industrialization:tesla_tower
  - extended_industrialization:aluminum_tesla_winding
  - extended_industrialization:annealed_copper_tesla_winding
  - extended_industrialization:copper_tesla_winding
  - extended_industrialization:electrum_tesla_winding
  - extended_industrialization:superconductor_tesla_winding
---

# 테슬라

테슬라 코일과 수신기를 사용하면 비용을 들여 EU를 무선으로 전송할 수 있습니다. 테슬라 네트워크 하나에는 송신기(테슬라 코일 또는 테슬라 타워)를 하나만 둘 수 있으며, 테슬라 수신기 수에는 자체 제한이 없습니다. 송신기마다 정해진 범위와 상시 소모 비용이 있습니다.

## 테슬라 교정기

테슬라 송신기를 수신기에 연결하려면, 먼저 테슬라 교정기를 들고 송신기에 **<KeyBind id="key.sneak" />** + **<KeyBind id="key.use" />**를 누르세요. 그런 다음 교정기를 든 채 원하는 수신기에 **<KeyBind id="key.use" />**만 누르면 연결됩니다.

<RecipeFor id="extended_industrialization:tesla_calibrator" />

## 테슬라 송신기

테슬라 송신기는 모든 테슬라 네트워크의 에너지 공급원입니다.

송신기는 전압이 정확히 같은 수신기에만 에너지를 보낼 수 있습니다. 예를 들어 고급 기계 외피를 넣은 테슬라 코일은 외피가 없는 테슬라 수신기에는 전송할 수 없지만, 역시 고급 기계 외피를 넣은 수신기에는 전송할 수 있습니다.

테슬라 코일의 상시 EU/t 소모 비용은 안에 넣은 외피의 전압(또는 외피가 없는 상태)에 따라 정해집니다.

<RecipeFor id="extended_industrialization:tesla_coil" />

테슬라 타워가 전송하는 전압은 사용한 에너지 입력 해치에 따라 정해집니다.

테슬라 타워의 상시 EU/t 소모 비용, 전송 한도, 범위는 사용한 권선에 따라 정해집니다. 권선별 세부 수치는 각 권선의 툴팁에 있습니다.

<Row>
	<GameScene zoom="0.75" interactive={true} fullWidth={false}>
		<MultiblockShape controller="extended_industrialization:tesla_tower" />
	</GameScene>
	<RecipeFor id="extended_industrialization:tesla_tower" />
</Row>

## 테슬라 수신기

테슬라 수신기는 송신기가 보낸 에너지가 도착하는 곳입니다.

테슬라 수신기는 받은 에너지를 저장하고 출력 면으로 내보냅니다. 다른 에너지 출력 블록처럼 케이블로 에너지를 뽑아낼 수도 있습니다.

<RecipeFor id="extended_industrialization:tesla_receiver" />

테슬라 수신 해치는 일반 테슬라 수신기와 같은 방식으로 에너지를 받지만, 멀티블록의 에너지 입력 해치로 작동합니다. 수신기와 그 에너지를 받을 에너지 입력 해치를 따로 둘 필요 없이 해치 하나로 합친 것입니다.

<RecipeFor id="extended_industrialization:lv_tesla_receiver_hatch" />