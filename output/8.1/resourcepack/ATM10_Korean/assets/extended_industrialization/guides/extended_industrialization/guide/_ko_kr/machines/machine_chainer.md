---
navigation:
  title: "기계 연결기"
  icon: "machine_chainer"
  parent: extended_industrialization:machines.md
categories:
  - machines
item_ids:
  - extended_industrialization:machine_chainer
  - extended_industrialization:machine_chainer_relay
---

# 기계 연결기

<GameScene zoom="2" interactive={true} fullWidth={true}>
	<ImportStructure src="machine_chainer_example.nbt" />
	<IsometricCamera yaw="180" pitch="30" />
</GameScene>

기계 연결기는 여러 기계, 통, 또는 `#extended_industrialization:machine_chainer/linkable` 태그가 있는 다른 인벤토리 블록을 일직선으로 최대 64블록까지 연결합니다. 연결된 인벤토리는 연결기를 통해 하나의 공유 인벤토리로 합쳐집니다. 연결기는 위아래를 포함해 어느 방향으로든 향하게 놓을 수 있습니다.

연결기는 아이템, 유체, 에너지 전송을 모두 지원합니다! 다만 에너지 전송량은 해당 등급 케이블 한 개 전송량의 3배로 제한되며, 전압이 맞지 않는 연결 기계의 에너지는 다룰 수 없습니다.

## 기계 연결 중계기

중계기는 연결기에 연결할 수 있지만 인벤토리가 없는 블록입니다. 연결한 기계 사이의 빈틈에 기계를 놓지 않아도 되도록 채움 블록으로 쓸 수 있습니다.

<RecipeFor id="extended_industrialization:machine_chainer_relay" />