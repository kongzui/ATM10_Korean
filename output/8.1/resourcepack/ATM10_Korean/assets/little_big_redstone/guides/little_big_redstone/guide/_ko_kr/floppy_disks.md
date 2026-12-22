---
navigation:
  title: "플로피 디스크"
  icon: "red_floppy_disk"
  position: 4
item_ids:
  - little_big_redstone:white_floppy_disk
  - little_big_redstone:light_gray_floppy_disk
  - little_big_redstone:gray_floppy_disk
  - little_big_redstone:black_floppy_disk
  - little_big_redstone:brown_floppy_disk
  - little_big_redstone:red_floppy_disk
  - little_big_redstone:orange_floppy_disk
  - little_big_redstone:yellow_floppy_disk
  - little_big_redstone:lime_floppy_disk
  - little_big_redstone:green_floppy_disk
  - little_big_redstone:cyan_floppy_disk
  - little_big_redstone:light_blue_floppy_disk
  - little_big_redstone:blue_floppy_disk
  - little_big_redstone:purple_floppy_disk
  - little_big_redstone:magenta_floppy_disk
  - little_big_redstone:pink_floppy_disk
---

# 플로피 디스크

<FloatingColumn align="right">
	<PaddedBox left="5">
		<RecipeFor id="red_floppy_disk" />
	</PaddedBox>
</FloatingColumn>

<FloatingColumn>
	<PaddedBox left="5" right="10" bottom="0">
		<Row gap="1">
			<ItemImage id="red_floppy_disk" />
			<ItemImage id="orange_floppy_disk" />
			<ItemImage id="yellow_floppy_disk" />
			<ItemImage id="lime_floppy_disk" />
		</Row>
		<Row gap="1">
			<ItemImage id="green_floppy_disk" />
			<ItemImage id="cyan_floppy_disk" />
			<ItemImage id="light_blue_floppy_disk" />
			<ItemImage id="blue_floppy_disk" />
		</Row>
		<Row gap="1">
			<ItemImage id="purple_floppy_disk" />
			<ItemImage id="magenta_floppy_disk" />
			<ItemImage id="pink_floppy_disk" />
			<ItemImage id="brown_floppy_disk" />
		</Row>
		<Row gap="1">
			<ItemImage id="white_floppy_disk" />
			<ItemImage id="light_gray_floppy_disk" />
			<ItemImage id="gray_floppy_disk" />
			<ItemImage id="black_floppy_disk" />
		</Row>
	</PaddedBox>
</FloatingColumn>

플로피 디스크를 사용하면 [마이크로칩](microchips.md)의 프로그램을 저장했다가 다른 마이크로칩에 간편하게 설치할 수 있습니다.

플로피 디스크를 들고 마이크로칩에 **<KeyBind id="key.sneak" />** + **<KeyBind id="key.use" />** 조합을 입력하면 마이크로칩의 프로그램이 플로피 디스크에 저장됩니다.

플로피 디스크에 프로그램을 저장한 뒤에는, 필요한 논리 부품과 레드스톤 비트가 있다면 마이크로칩에 사용 키(**<KeyBind id="key.use" />**)를 눌러 설치할 수 있습니다. 보조 손에 플로피 디스크를 든 채 마이크로칩을 설치해도 됩니다. 프로그램을 설치할 때는 [논리 배열](logic_arrays.md)에 든 아이템도 인벤토리에 있는 것으로 칩니다. 플로피 디스크를 들고 마이크로칩을 바라보면 프로그램 설치에 필요한 아이템이 단축 바 위에 표시됩니다.

프로그램을 내 컴퓨터에 저장하고 불러올 수도 있습니다! 플로피 디스크를 들고 (마이크로칩을 바라보지 않은 상태에서) 사용 키(**<KeyBind id="key.use" />**)를 누르면 메뉴가 열립니다. "저장" 버튼은 현재 저장된 프로그램을 "프로그램 이름" 입력란에 적은 이름의 파일로 저장합니다. "불러오기" 버튼은 적은 이름의 파일에서 프로그램을 불러옵니다. 그 이름의 파일이 없으면 "불러오기" 버튼을 누를 수 없습니다. 저장한 프로그램은 게임 디렉터리의 **/little_big_redstone/microchips** 디렉터리에 보관됩니다. 이 파일은 어느 월드와 서버에서든 사용할 수 있습니다.