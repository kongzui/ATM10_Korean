# 모드 번역 현황

ATM10 8.1의 모든 모드 문구를 번역했고, 전체를 한 번씩 재검수했어요. 최신 배포는 8.1-stable.28이에요.
이 문서는 "이 모드는 어디에 속하고, 어떤 퀘스트와 함께 봐야 하고, 예전에 무엇을 고쳤나"를 찾는 표예요.

- 모드팩 기준: All the Mods 10 8.1, Minecraft 1.21.1, 모드 JAR 488개, 퀘스트 챕터 66개
- 한국어 언어 파일: 네임스페이스 412개(재검수 계열 293개, 그 밖에 119개)
- `output/7.1`은 stable.1로 보존해요. 따로 요청받을 때만 고쳐요.

## 계열별 목록

번호는 재검수했던 순서예요. 모드를 다시 손볼 때는 같은 줄의 네임스페이스와 퀘스트 챕터를 함께 봐요.
기록의 숫자는 첫 재검수, 두 번째 재점검 순서예요.

| 번호 | 계열 | 언어 네임스페이스 | 퀘스트 챕터 | 기록 |
|---|---|---|---|---|
| 1 | 팩 공통 진행 퀘스트 | `kubejs`, `atm`, `atm10_localization`, `allthetweaks`, `ftbquestslangsplitter` | `welcome`, `mainquestline_part_1`, `allthemodium`, `chapter_2_the_star`, `achapter_2r_6the_atm_star`, `tips_and_tricks`, `building_tips`, `bounty_board`, `basic_tools`, `basic_armor`, `basic_power`, `basic_logistics`, `storage`, `generators`, `food_and_farming`, `chapter.snbt`, `chapter_group.snbt`, `file.snbt`, `reward_table.snbt` | [1](done/rereview/quality_rereview_pack_progress.md) [2](done/rereview/quality_rereview_term_pass.md) [3](done/rereview/quality_rereview_pack_progress_2.md) |
| 2 | 항상 보는 공통 UI | `jei`, `jade`, `ftbquests`, `ftbchunks`, `ftbteams`, `ftbultimine`, `ftbessentials`, `ftbfiltersystem`, `journeymap`, `curios`, `waystones`, `naturescompass`, `explorerscompass` | - | [1](done/rereview/quality_rereview_common_ui.md) [2](done/rereview/quality_rereview_common_ui_2.md) [3](done/rereview/quality_rereview_common_ui_recheck.md) |
| 3 | Sophisticated 계열 | `sophisticatedcore`, `sophisticatedbackpacks`, `sophisticatedstorage`, `sophisticatedstorageinmotion` | - | [1](done/rereview/quality_rereview_sophisticated.md) [2](done/rereview/quality_rereview_sophisticated_2.md) |
| 4 | 인벤토리·정보·가이드 UI | `appleskin`, `enchdesc`, `moreoverlays`, `tombstone`, `lootr`, `polymorph`, `craftingtweaks`, `controlling`, `mousetweaks`, `invtweaks`, `trashslot`, `betteradvancements`, `betteradvancedtooltips`, `guideme`, `patchouli`, `modonomicon`, `akashictome`, `tempad`, `tempad_static`, `jearchaeology` | - | [1](done/rereview/quality_rereview_info_ui.md) [2](done/rereview/quality_rereview_info_ui_2.md) |
| 5 | 초반 기반 도구·기계·물류 | `ironfurnaces`, `mininggadgets`, `buildinggadgets2`, `constructionstick`, `simplemagnets`, `ironjetpacks`, `bhc`, `toolbelt`, `easy_villagers`, `itemcollectors`, `mob_grinding_utils`, `functionalstorage`, `pocketstorage`, `enderstorage`, `pipez`, `moderndynamics`, `xnet`, `generatorgalore`, `energymeter`, `quarryplus` | - | [1](done/rereview/quality_rereview_early_infra.md) [2](done/rereview/quality_rereview_early_infra_2.md) |
| 6 | Allthemodium·ATM 광물 | `allthemodium`, `allthearcanistgear`, `allthewizardgear`, `alltheores`, `allthecompressed` | - | [1](done/rereview/quality_rereview_atm_ores.md) [2](done/rereview/quality_rereview_atm_ores_2.md) |
| 7 | Applied Energistics 2와 애드온 | `ae2`, `ae2wtlib`, `advanced_ae`, `extendedae`, `expandedae`, `megacells`, `appflux`, `enderdrives`, `ae2importexportcard`, `ae2netanalyser`, `merequester`, `arseng`, `ae2ct`, `aeinfinitybooster`, `appmek`, `immeng`, `soulplied_energistics` | `applied_energistics_2`, `extended__advanced_ae` | [1](done/rereview/quality_rereview_ae2.md) [2](done/rereview/quality_rereview_ae2_2.md) |
| 8 | Mekanism 계열 | `mekanism`, `mekanismgenerators`, `mekanismtools`, `mekmm`, `mekanismcovers`, `mekanisticrouters`, `jei_mekanism_multiblocks`, `gmut` | `mekanism`, `mekanism_reactors` | [1](done/rereview/quality_rereview_mekanism.md) [2](done/rereview/quality_rereview_mekanism_2.md) |
| 9 | Mystical Agriculture | `mysticalagriculture`, `mysticalagradditions` | `elmystical_agriculturerr` | [1](done/rereview/quality_rereview_mystical.md) [2](done/rereview/quality_rereview_mystical_2.md) |
| 10 | Apotheosis 계열·Gateways | `apotheosis`, `apothic_attributes`, `apothic_enchanting`, `apothic_spawners`, `gateways` | `apotheosis_2`, `apotheosis_gear`, `apothic_enchanting` | [1](done/rereview/quality_rereview_10_12.md) |
| 11 | Artifacts·Relics | `artifacts`, `relics`, `reliquified_artifacts` | `artifacts`, `relics` | [1](done/rereview/quality_rereview_10_12.md) |
| 12 | Refined Storage 계열 | `refinedstorage`, `extradisks`, `extrastorage`, `universalgrid`, `refinedtypes`, `cabletiers`, `interdimensionalwirelesstransmitter`, `stepcrafter`, `refinedstorage_curios_integration`, `refinedstorage_jei_integration`, `refinedstorage_mekanism_integration`, `refinedstorage_quartz_arsenal` | `refined_storage` | [1](done/rereview/quality_rereview_10_12.md) |
| 13 | Create 계열 | `create`, `create_dragons_plus`, `createaddition`, `create_enchantment_industry`, `create_aquatic_ambitions`, `create_hypertube`, `bellsandwhistles` | `create` | [1](done/rereview/quality_rereview_create.md) |
| 14 | Productive Bees·Trees | `productivebees`, `modularbees`, `productivetrees` | `productive_bees`, `productive_trees` | [1](done/rereview/quality_rereview_productive.md) |
| 15 | 전력 | `powah`, `lollipop`, `fluxnetworks`, `bigreactors`, `zerocore`, `enderio` | `powah`, `extreme_reactors` | [1](done/rereview/quality_rereview_power.md) |
| 16 | Modern Industrialization 계열 | `modern_industrialization`, `extended_industrialization`, `industrialization_overdrive` | `mi_steam`, `mi_electric`, `mi_digital`, `mi_endgame` | [1](done/rereview/quality_rereview_modern_industrialization.md) |
| 17 | Draconic Evolution | `draconicevolution` | `draconic_evolution` | [1](done/rereview/quality_rereview_draconic.md) |
| 18 | Silent Gear 계열 | `silentgear`, `silentlib`, `silentgems`, `sgearmetalworks` | `silent_gear` | [1](done/rereview/quality_rereview_silentgear.md) |
| 19 | Just Dire Things | `justdirethings` | `justdirethings` | [1](done/rereview/quality_rereview_justdirethings.md) |
| 20 | Ars Nouveau 계열 | `ars_nouveau`, `ars_additions`, `ars_elemancy`, `ars_elemental`, `ars_creo`, `ars_controle`, `ars_technica`, `ars_ocultas`, `ars_unification`, `not_enough_glyphs`, `starbunclemania` | `ars_nouveau` | [1](done/rereview/quality_rereview_ars_nouveau.md) |
| 21 | Iron's Spells 계열 | `irons_spellbooks`, `irons_jewelry`, `irons_lib`, `irons_patreon_lib` | `iron_spells_and_spellbooks` | [1](done/rereview/quality_rereview_irons_spells.md) |
| 22 | The Twilight Forest | `twilightforest` | `twilight_forest` | [1](done/rereview/quality_rereview_twilight.md) |
| 23 | Ice and Fire | `iceandfire` | `ice__fire` | [1](done/rereview/quality_rereview_ice_and_fire.md) |
| 24 | 차원·보스 6종 | `aether`, `the_bumblezone`, `eternal_starlight`, `deeperdarker`, `undergarden`, `cataclysm` | `aether`, `bumblezone`, `eternal_starlight`, `deeper_and_darker`, `undergarden`, `cataclysm` | [1](done/rereview/quality_rereview_dimensions.md) |
| 25 | Occultism | `occultism` | `occultism` | [1](done/rereview/quality_rereview_occultism.md) |
| 26 | Immersive Engineering | `immersiveengineering` | `immersive_engineering` | [1](done/rereview/quality_rereview_immersive_engineering.md) |
| 27 | PneumaticCraft | `pneumaticcraft` | `pneumaticcraft` | [1](done/rereview/quality_rereview_pneumaticcraft.md) |
| 28 | Industrial Foregoing | `industrialforegoing`, `industrialforegoingsouls` | `industrial_foregoing` | [1](done/rereview/quality_rereview_industrial_foregoing.md) |
| 29 | Oritech | `oritech` | `oritech` | [1](done/rereview/quality_rereview_oritech.md) |
| 30 | Integrated Dynamics 계열 | `integrateddynamics`, `integrateddynamicscompat`, `integratedterminals`, `integratedterminalscompat`, `integratedtunnels`, `integratedcrafting`, `integratedscripting` | `integrated_dynamics` | [1](done/rereview/quality_rereview_integrated_dynamics.md) |
| 31 | 소형 자동화 | `hostilenetworks`, `modularrouters`, `pylons`, `laserio`, `mffs`, `xycraft_core`, `xycraft_machines`, `xycraft_world`, `xycraft_override` | `hostile_neural_networks`, `modular_router`, `pylons`, `xycraft` | [1](done/rereview/quality_rereview_small_automation.md) |
| 32 | Theurgy·Mahou Tsukai | `theurgy`, `mahoutsukai` | `theurgy`, `mahou_tsukai` | [1](done/rereview/quality_rereview_theurgy_mahou.md) |
| 33 | 기타 마법 | `forbidden_arcanus`, `evilcraft`, `evilcraftcompat`, `naturesaura`, `rootsclassic`, `reliquary` | `forbidden__arcanus`, `evilcraft`, `natures_aura` | [1](done/rereview/quality_rereview_other_magic.md) |
| 34 | 8.1 신규 콘텐츠 | `neovitae`, `auroral`, `ad_astra`, `ad_astra_giselle_addon`, `logisticsnetworks` | `neo_vitae`, `auroral` | [1](done/rereview/quality_rereview_new_content_8_1.md) |
| 35 | MineColonies 계열 | `minecolonies`, `structurize`, `domum_ornamentum`, `blockui` | - | [1](done/rereview/quality_rereview_minecolonies.md) |
| 36 | 음식·농업 | `farmersdelight`, `cookingforblockheads`, `farmingforblockheads`, `pamhc2crops`, `pamhc2foodcore`, `pamhc2foodextended`, `pamhc2trees`, `herbsandharvest`, `merrymaking`, `aquaculture`, `sushigocrafting`, `botanypots` | - | [1](done/rereview/quality_rereview_food_farming.md) |
| 37 | 기타 기술 | `actuallyadditions`, `railcraft`, `stevescarts`, `rftoolsbase`, `rftoolsbuilder`, `rftoolspower`, `rftoolsstorage`, `rftoolsutility`, `computercraft`, `advancedperipherals`, `morered`, `sfm`, `little_big_redstone`, `redstonepen`, `compactmachines`, `productivemetalworks` | `railcraft` | [1](done/rereview/quality_rereview_other_tech.md) |
| 38 | SecurityCraft·Supplementaries | `securitycraft`, `supplementaries`, `amendments` | - | [1](done/rereview/quality_rereview_security_supplementaries.md) |
| 39 | 생물 군계·구조물·몹 | `biomeswevegone`, `regions_unexplored`, `dungeons_arise`, `betterdungeons`, `bettermineshafts`, `betterdeserttemples`, `betterendisland`, `betterwitchhuts`, `betterfortresses`, `betterstrongholds`, `betteroceanmonuments`, `betterjungletemples`, `repurposed_structures`, `mvs`, `mns`, `mss`, `mes`, `endermanoverhaul`, `creeperoverhaul`, `livingthings`, `variantsandventures` | - | [1](done/rereview/quality_rereview_biomes_structures_mobs.md) |
| 40 | 클라이언트 설정 UI | `fancymenu`, `sodium-extra`, `iris`, `iris_search`, `fzzy_config`, `extremesoundmuffler`, `auroras`, `rainbows`, `mifa` | - | [1](done/rereview/quality_rereview_client_ui.md) |
| 41-1 | BiblioCraft 계열 | `bibliocraft`, `bibliowoods`, `bibliobiomes` | - | [1](done/rereview/quality_rereview_building_biblio.md) |
| 41-2 | 가구·색 블록·조명·유리 | `handcrafted`, `refurbished_furniture`, `dyenamics`, `dyenamicsandfriends`, `framedblocks`, `xtonesreworked`, `everythingcopper`, `luminax`, `simplylight`, `additional_lights`, `glassential`, `connectedglass`, `factory_blocks` | - | [1](done/rereview/quality_rereview_building_furniture.md) |
| 41-3 | Macaw's | `mcwdoors`, `mcwbridges`, `mcwroofs`, `mcwholidays`, `mcwlights`, `mcwfences`, `mcwpaths`, `mcwwindows`, `mcwfurnitures`, `mcwstairs`, `mcwtrpdoors` | - | [1](done/rereview/quality_rereview_building_macaws.md) |
| 41-4 | 무늬 블록 | `chipped`, `chisel`, `rechiseled`, `rechiseledcreate` | - | [1](done/rereview/quality_rereview_building_chisel.md) |

Mekanism, Allthemodium, 초반 도구처럼 KubeJS 툴팁이나 Ponder가 딸린 계열은
[재검수 안내서](REREVIEW_GUIDE.md) 6장의 `안내서와 책`에서 만드는 스크립트를 확인해요.

## 번역 누락 보충으로 채운 모드

재검수 번호가 없는 119개 네임스페이스예요. `ftblibrary`와 `productivelib`을 뺀 117개는 한국어가 아예 없던 모드이고, 번역 원본은
`working/missing_translation/`이에요. 방법과 분량은 [보고서](done/reports/8.1/missing_translation.md)에 있어요.

`accessories`, `additionalentityattributes`, `ae2addonlib`, `ae2wtlib_api`, `almostunified`, `apollib`, `balm`, `bcc`, `bookshelf`, `borderless`, `brandonscore`, `bridgingmod`, `bwncr`, `caelus`, `camol`, `charginggadgets`, `chromacarvings`, `cloth-config2`, `cloudglass`, `cobblegengalore`, `codechickenlib`, `colorfulhearts`, `colorwheel`, `comforts`, `common_storage_lib`, `commoncapabilities`, `cosmeticarmorreworked`, `crafting_on_a_stick`, `crashutilities`, `cristellib`, `crystalix`, `ctm`, `ctov`, `cucumber`, `cumulus_menus`, `cyclopscore`, `darkmodeeverywhere`, `dimstorage`, `disenchanting_table`, `drippyloadingscreen`, `dummmmmmy`, `dysoncubeproject`, `elevatorid`, `entangled`, `fastbench`, `fireproofboats`, `flywheel`, `formations`, `ftblibrary`, `fusion`, `getittogetherdrops`, `hardenedarmadillos`, `imfast`, `invasiveopts`, `jupiter`, `justenoughbreeding`, `justenoughprofessions`, `justzoom`, `keybindbundles`, `keybindspurger`, `kubejstweaks`, `laserbridges`, `lionfishapi`, `mcjtylib`, `measurements`, `memorysettings`, `modernfix`, `moogs_structures`, `moonlight`, `mostructures`, `multipiston`, `neo_auth`, `nitrogen_internals`, `nochatreports`, `notenoughanimations`, `nuggets`, `observable`, `olympus`, `oracle_index`, `owo`, `placebo`, `polylib`, `ponder`, `potionsmaster`, `productivelib`, `rangedpumps`, `repeatable_trial_vaults`, `resourcefulconfig`, `restrictions`, `sauce`, `sawmill`, `searchables`, `shiny`, `shrink`, `simple_weather`, `simplebackups`, `smithingtemplateviewer`, `sodium`, `solcarrot`, `spectrelib`, `storagedelight`, `supermartijn642corelib`, `terrablender`, `tesseract_api`, `tiab`, `titanium`, `toastcontrol`, `torchmaster`, `transfer_labels`, `trashcans`, `treetap`, `trender`, `trophymanager`, `untranslateditems`, `utilitarian`, `utilityvest`, `wirelesschargers`, `wstweaks`, `yet_another_config_lib_v3`

## 일부러 영어로 둔 것

- 공식 모드명, 키보드 키, 단위, 알고리즘 이름 101키. 이유는 `working/missing_translation/keep_english.json`에 있어요.
- 플레이어에게 보이지 않는 예제·시험 자료(Modonomicon 예제 책, Patchouli 시험 책 등).
- 언어 키 없이 코드에 박힌 문구(AppleSkin F3, Mouse Tweaks 설정, EnderDrives 동적 툴팁과 채팅, Better Advanced
  Tooltips의 `Fuel:`). 이유와 다시 검토할 조건은 [보조 번역 문서](AUXILIARY_TRANSLATION_SCRIPTS.md)에 있어요.
- Tombstone의 산호 성가 두루마리 20편. 모드가 JAR 안의 영어 파일만 읽어서 바꿀 수 없어요.
