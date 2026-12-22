---
navigation:
  parent: example-setups/example-setups-index.md
  title: 양동이 채우기
  icon: minecraft:water_bucket
---

# 양동이 채우기

[양동이 비우기](bucket-emptier.md)도 참고하세요.

<ItemLink id="pattern_provider" />를 사용하므로 [자동 제작](../ae2-mechanics/autocrafting.md) 구성에 통합해
쓰는 장치입니다.

살다 보면 번거롭게도 유체 자체가 아니라 유체가 든 양동이가 필요할 때가 있죠. Thermal Expansion의
Fluid Transposer 같은 기계가 대신해 주기도 하지만, 그런 편리한 모드가 늘 있는 것은 아닙니다. 다행히 바닐라
Minecraft에는 조금 덜 편리한 방법인 <ItemLink id="minecraft:dispenser" />가 있습니다.

**[패턴 인코딩 터미널](../items-blocks-machines/terminals.md#pattern-encoding-terminal)의 유체 대체 기능을
사용하면 제작법에서 양동이 대신 유체 자체를 사용할 수 있으므로 이 장치가 필요 없는 경우도 많습니다.**

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/bucket_filler.snbt" />

<BoxAnnotation color="#dddddd" min="2 1 0" max="3 2 1">
        (1) 패턴 공급기: 제작 잠그기를 "레드스톤 신호를 받으면"으로 설정하고 관련 가공 패턴을 넣습니다.

        <Row>
        ![채우기 패턴](../assets/diagrams/water_fill_pattern_small.png)
        ![채우기 패턴](../assets/diagrams/lava_fill_pattern_small.png)
        </Row>
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="3 1.1 0.1" max="3.2 1.9 0.9">
        (2) 인터페이스: 기본 설정을 사용합니다.
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="3.1 1.1 0.8" max="3.9 1.9 1">
        (3) 저장 버스 1: 기본 설정을 사용합니다.
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="4.05 1.05 0.8" max="4.95 1.95 1">
        (4) 형성 평면: 반전 카드를 사용해 양동이를 차단 목록으로 필터링합니다.
        <Row><ItemImage id="minecraft:bucket" scale="2" /><ItemImage id="inverter_card" scale="2" /></Row>
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="3.2 2 1.2" max="3.8 2.2 1.8">
        (5) 반입 버스: 반전 카드를 사용해 양동이를 차단 목록으로 필터링합니다.
        <Row><ItemImage id="minecraft:bucket" scale="2" /><ItemImage id="inverter_card" scale="2" /></Row>
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="2.1 2 0.1" max="2.9 2.2 0.9">
        (6) 저장 버스 2: 기본 설정을 사용합니다.
  </BoxAnnotation>

<DiamondAnnotation pos="0 1.5 0.5" color="#00ff00">
        주 네트워크로 연결
    </DiamondAnnotation>

  <IsometricCamera yaw="225" pitch="45" />
</GameScene>

## 설정

* <ItemLink id="pattern_provider" /> (1)은 제작 잠그기를 "레드스톤 신호를 받으면"으로 설정하고 관련
  <ItemLink id="processing_pattern" />을 넣습니다.

    ![채우기 패턴](../assets/diagrams/water_fill_pattern.png)
    ![채우기 패턴](../assets/diagrams/lava_fill_pattern.png)

* <ItemLink id="interface" /> (2)는 기본 설정을 사용합니다.
* 첫 번째 <ItemLink id="storage_bus" /> (3)은 기본 설정을 사용합니다.
* <ItemLink id="formation_plane" /> (4)는 반전 카드를 사용해 양동이를 차단 목록으로 필터링합니다.
  <Row><ItemImage id="minecraft:bucket" scale="2" /><ItemImage id="inverter_card" scale="2" /></Row>
* <ItemLink id="import_bus" /> (5)도 반전 카드를 사용해 양동이를 차단 목록으로 필터링합니다.
  <Row><ItemImage id="minecraft:bucket" scale="2" /><ItemImage id="inverter_card" scale="2" /></Row>
* 두 번째 <ItemLink id="storage_bus" /> (6)은 기본 설정을 사용합니다.

## 작동 방식

1. <ItemLink id="pattern_provider" />가 재료를 <ItemLink id="interface" />로 밀어냅니다. 실제로는 저장 버스와
   형성 평면을 공급기 면의 연장처럼 취급해 바로 통과시키므로 아이템이 인터페이스 안에 들어가지는 않습니다.
2. [파이프 서브네트워크](pipe-subnet.md#providing-to-multiple-places)와 <ItemLink id="formation_plane" />의
   작동 방식에 따라 양동이는 <ItemLink id="minecraft:dispenser" /> 안으로 들어가고 형성 평면은 유체를 놓습니다.
3. <ItemLink id="minecraft:comparator" />가 발사기의 양동이를 감지해 발사기에 전원을 공급하는 동시에
   <ItemLink id="pattern_provider" />를 잠급니다.
4. 발사기가 양동이로 유체를 퍼 올려 내부에 채워진 양동이가 남습니다.
5. <ItemLink id="import_bus" />가 채워진 양동이를 발사기에서 꺼내 <ItemLink id="storage_bus" />를 통해
   패턴 공급기에 저장하여 주 네트워크로 돌려보냅니다.
6. 비교기가 발사기가 비었음을 감지해 패턴 공급기의 잠금을 풉니다.
