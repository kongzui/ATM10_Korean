---
navigation:
  title: "고압!"
  icon: "modern_industrialization:pressurizer"
  position: 202
  parent: modern_industrialization:midgame.md
item_ids:
  - modern_industrialization:pressurizer
  - modern_industrialization:high_pressure_large_steam_boiler
  - modern_industrialization:high_pressure_advanced_large_steam_boiler
  - modern_industrialization:large_steam_turbine
  - modern_industrialization:heat_exchanger
  - modern_industrialization:hv_steam_turbine
---

# 고압!

## 가압기

<GameScene zoom="2" interactive={true} fullWidth={true}>
    <MultiblockShape controller="pressurizer" />
</GameScene>

가압기는 티타늄으로 만드는 새로운 멀티블록으로, 물을 고압수로, 증기를 고압 증기로 바꾸며 그 반대도 가능합니다.

<Recipe id="modern_industrialization:electric_age/machine/pressurizer_asbl" />

## 고압 대형 증기 보일러

<GameScene zoom="2" interactive={true} fullWidth={true}>
    <MultiblockShape controller="high_pressure_large_steam_boiler" />
</GameScene>

고압수를 얻을 수 있게 되면, 고압 대형 증기 보일러를 활용해 고압 증기를 만들 수 있습니다.

고압 증기 1밀리버킷은 일반 증기 8 mB, 즉 8 EU에 해당합니다.

<Recipe id="modern_industrialization:electric_age/machine/high_pressure_large_steam_boiler_asbl" />

## 고압 고급 대형 증기 보일러

<GameScene zoom="2" interactive={true} fullWidth={true}>
    <MultiblockShape controller="high_pressure_advanced_large_steam_boiler" />
</GameScene>

나중에는 고압 대형 증기 보일러의 고급 버전도 만들 수 있습니다.

## 대형 증기 터빈

<GameScene zoom="2" interactive={true} fullWidth={true}>
    <MultiblockShape controller="large_steam_turbine" />
</GameScene>

대형 증기 터빈은 일반 증기와 고압 증기를 모두 EU로 변환하며, 최대 16384 EU/t를 생산합니다! **하지만 일반 물이나 고압수는 돌려주지 않습니다.**

<Recipe id="modern_industrialization:electric_age/machine/large_steam_turbine_asbl" />

## 열교환기

<GameScene zoom="2" interactive={true} fullWidth={true}>
    <MultiblockShape controller="heat_exchanger" />
</GameScene>

물을 고압수로 만드는 데는 에너지가 많이 들지만, 터빈은 고압수를 돌려주지 않습니다! 열교환기를 사용하면 고압수를 회수해 다시 순환시킬 수 있습니다.

<Recipe id="modern_industrialization:electric_age/machine/heat_exchanger_asbl" />

## HV 증기 터빈

좀 작은 규모의 발전을 원하신다면, HV 증기 터빈을 사용해보세요. 512 EU/t 만큼의 발전이 가능하지만, 일반적인 증기만을 받아들입니다.

<Recipe id="modern_industrialization:electric_age/machine/hv_steam_turbine_asbl" />
