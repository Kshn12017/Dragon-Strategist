# Dragon Strategist - Changelog

All notable changes to this project will be documented in this file.

---
markdown

## [0.3.0] - Expanded RPG Systems
**Status:** Prototype In Development

This update significantly expands Dragon Strategist from its original investigation-focused prototype into a story-driven RPG. It introduces a foundation for turn-based combat, character progression, equipment, inventory, crafting, shops, and quest progression.

### Added

#### 1. Combat System
Expanded the original turn-based combat framework.

Features:
- Multi-combatant turn queue supporting the player, companions, and multiple enemies.
- Initiative-based turn ordering.
- First-turn enemy and companion action dispatch.
- Automatic skipping of defeated combatants.
- Victory and defeat detection.
- Automatic battle progression.
- Combat log with multi-message battle history.
- Physical and magical damage calculations.
- Critical hit calculations.
- Resource recovery.
- Combat termination when battles end or the player flees or surrenders.

Implemented player combat actions:
- Basic Attack.
- Skills.
- Items.
- Defend.
- Heal.
- Support.
- Talk.
- Flee.
- Surrender.

#### 2. Skills and Magic
Expanded the skill framework with physical and magical abilities.

Features:
- Physical and magical power calculations.
- Stamina and MP resource costs.
- Hit and evasion calculations.
- Critical hit support.
- Skill cooldowns.
- Elemental interactions.
- Status effect application.
- Level-based skill unlocks.

Implemented starting skills:
- Power Strike.
- Fireball.

#### 3. Status Effects
Introduced the status effect system.

Implemented effects:
- Attack Down.
- Defense Down.
- Bleed.

Features:
- Status effect duration tracking.
- Turn-based duration updates.
- Resistance-based status effect blocking.
- Integration with combat calculations and enemy AI.

#### 4. Enemy AI
Significantly improved enemy decision-making.

Features:
- Weighted skill selection.
- Resource-aware skill usage.
- Enemy resource recovery.
- Debuff targeting.
- Wounded target preference.
- Focus fire against targets affected by Defense Down.
- Multiple-enemy encounter support.
- Defeated target handling.

Boss-specific features:
- Tier-matched elemental shields.
- Bosses do not spend MP or Stamina.

#### 5. Enemy Framework and Progression
Expanded enemy prototypes and encounter generation.

Enemy attributes include:
- HP.
- Attack.
- Defense.
- Agility.
- Stamina.
- MP.
- XP rewards.
- Enemy type.
- Elemental affinities.
- Progression tier.
- Level-scaled loot and Gold rewards.

Implemented enemy progression tiers:

| Tier | Level Range |
|---|---|
| Low | 1-30 |
| Mid | 31-60 |
| Endgame | 61-100 |

Additional features:
- Enemy progression scaling.
- Enemy reset functionality.
- Level-scaled loot.
- Level-scaled Gold rewards.
- Region-based encounter generation through `spawn_region_enemies`.
- Region encounter level bands.

Current enemy roster:
- Goblin.
- Goblin Archer.
- Tide Adept.
- Stone Warden.
- Glacier Mage.
- Briar Oracle.
- Storm Harpy.
- Dawn Sentinel.
- Fire Drake.
- Tide Sovereign.
- Worldroot Titan.

#### 6. Player Progression
Implemented the player leveling and progression system.

Features:
- Experience gain.
- Level-up processing.
- Three stat points awarded per level.
- Dynamic stat growth.
- Level-based skill unlocks.
- Existing saves synchronize unlocked skills when combat begins.

Starting skills:
- Power Strike.
- Fireball.

#### 7. Player Statistics
Implemented the expanded player attribute framework.

Player attributes:
- Strength.
- Defense.
- Constitution.
- Agility.
- Dexterity.
- Intelligence.
- Wisdom.
- Resistance.
- Luck.
- Charisma.

Derived combat calculations:
- Maximum HP.
- Maximum MP.
- Maximum Stamina.
- Physical Damage.
- Magic Power.
- Accuracy.
- Evasion.
- Initiative.
- Critical Hit Chance.
- Status Resistance.
- Healing Power.
- Defensive Damage Reduction.
- HP Regeneration.

#### 8. Companions
Expanded companion combat integration.

Features:
- Companion class and combatant integration.
- Companion initiative support.
- Companion AI attack turns.
- Companion participation in the shared turn queue.
- Multi-combatant battle architecture.

#### 9. Inventory System
Implemented inventory management.

Features:
- Material inventory.
- Consumable inventory.
- Health Potion usage during combat.
- Health Potion usage outside combat.
- Inventory integration with shops and crafting.

#### 10. Healing and Consumables
Implemented Health Potion functionality.

Features:
- Wisdom-scaled healing calculations.
- HP restoration.
- Prevention of Health Potion consumption when the player is at full HP.
- Combat and non-combat item usage.
- Constitution-based HP regeneration at the beginning of player battle turns.

#### 11. Equipment System
Implemented equipment management.

Supported equipment slots:
- Weapons.
- Armor.
- Accessories.

Features:
- Equipping and unequipping equipment.
- Equipment bonuses integrated into player statistics.
- Physical power bonuses.
- Magical power bonuses.
- Defense bonuses.
- Status resistance bonuses.
- Initiative bonuses.
- Critical hit chance bonuses.

Initial equipment:
- Iron Sword (+5 Strength).
- Basic Staff (+5 Intelligence).

#### 12. Crafting System
Introduced the crafting system.

Implemented recipes:
- Warden Armor.
- Stormwrought Charm.

Features:
- Recipe definitions.
- Material requirements.
- Crafting cost validation.
- Crafted equipment integration.

#### 13. Shop System
Introduced the in-game shop.

Current shop inventory:
- Health Potions.
- Starter weapons.
- Starter gear.

Features:
- Gold-based purchases.
- Purchase cost validation.
- Inventory integration.
- Equipment integration.
- Purchases disabled during combat.

#### 14. Quest System
Implemented quest progression.

Features:
- Quest objective tracking.
- Captain-related prologue events.
- Burned Barn investigation progression.
- Quest completion detection.
- Typed XP and item rewards.
- One-time quest reward distribution.

#### 15. Investigation and Deduction
Expanded the original investigation framework.

Features:
- Investigation clue collection.
- Clue review.
- Deduction checks.
- Multiple deduction outcomes.
- Investigation-based ending states.

#### 16. Battle UI
Introduced a revised scene-first battle interface.

Interface elements:
- Party vitals.
- Selected-target status.
- Skill selection grid.
- Battle log.
- Player action column.
- Enemy target list.

The revised interface supports multiple enemies and displays relevant combat information during battles.

### Improvements and Fixes

- Improved multi-enemy encounter handling.
- Improved turn queue management.
- Fixed first-turn enemy and companion action dispatch.
- Improved defeated combatant handling.
- Improved enemy target selection.
- Added resource-aware enemy skill selection.
- Improved status effect duration handling.
- Added automatic skill synchronization for existing saves.
- Prevented Health Potion consumption at full HP.
- Prevented shop purchases during combat.
- Prevented duplicate quest rewards.
- Integrated equipment bonuses into player combat calculations.
- Expanded battle state management.

### Technical Improvements

- Expanded Combatant framework.
- Multi-combatant turn queue architecture.
- Multiple-enemy encounter support.
- Resource management helpers.
- Skill resource validation.
- Battle state tracking.
- Combat debugging utilities.
- Equipment stat integration.
- Progression synchronization.
- Region-based enemy spawning.
- Quest reward validation.
- Inventory, crafting, and shop integration.

### Known Issues

- Interactive playtesting has not yet been completed.
- Runtime regressions may still exist despite successful project linting.
- Save/load compatibility across the expanded RPG systems requires testing.
- Background music and audio integration remain incomplete.
- The `mystery.ogg` music file is referenced but missing from `game/audio/`.

### Validation

- Ren'Py 8.5.3 project lint completes successfully.
- No script errors reported by lint.
- Current lint warning is limited to the missing `mystery.ogg` music asset.
- Interactive runtime testing remains pending.

### Next Development Priorities

1. Add `mystery.ogg` or remove/replace its reference.
2. Run the game and perform comprehensive interactive playtesting.
3. Test combat turns, target selection, fleeing, and surrender.
4. Test status effects, cooldowns, elemental interactions, and boss shields.
5. Test level progression and skill unlocks.
6. Validate quest progression and one-time rewards.
7. Test equipment stat calculations and equipment management.
8. Test crafting recipes, material requirements, and costs.
9. Test shop purchases and Gold handling.
10. Validate region-based enemy spawning and progression scaling.
11. Test save/load compatibility across all implemented RPG systems.
12. Fix runtime regressions discovered during testing.

---

## [0.2.0] - RPG Systems Foundation

Status: Prototype In Development

### Added

#### Player Progression

* Player leveling system.
* Experience gain system.
* Level-up processing.
* Stat point rewards on level up (+3 points).
* Dynamic stat growth support.
* Foundation for stat allocation system.

#### Player Statistics

Added the following player attributes:

* Strength
* Defense
* Constitution
* Agility
* Dexterity
* Intelligence
* Wisdom
* Resistance
* Luck
* Charisma

Added derived combat calculations for:

* Maximum HP
* Maximum MP
* Maximum Stamina
* Physical Damage
* Magic Power
* Accuracy
* Evasion
* Initiative
* Critical Hit Chance
* Status Resistance
* Healing Power
* Defensive Damage Reduction
* HP Regeneration

#### Combat System

Implemented turn-based combat framework.

Features include:

* Battle initialization.
* Turn queue generation.
* Initiative-based turn order.
* Player turns.
* Enemy turns.
* Companion turn support.
* Battle state management.
* Victory detection.
* Defeat detection.
* Automatic dead combatant skipping.
* Combat log system.
* Multi-message battle history.
* Automatic battle progression.
* Physical damage calculations.
* Critical hit support.
* Defend action support.
* Resource recovery system.
* HP regeneration support.

#### Skills

Added skill framework.

Current implementation:

* Skill class.
* Resource cost system.
* Stamina-based skill support.
* MP-based skill support.
* First combat skill:

  * Power Strike

#### Resources

Added combat resource systems:

* HP
* MP
* Stamina

Resource recovery implemented for:

* Player
* Enemies

#### Equipment

Added equipment framework.

Current equipment:

* Iron Sword (+5 Strength)
* Basic Staff (+5 Intelligence)

Equipment bonuses are included in combat calculations.

#### Enemies

Created enemy framework.

Enemy attributes include:

* HP
* Attack
* Defense
* Agility
* Stamina
* MP
* XP Reward
* Enemy Type

Added enemy reset functionality to properly restore combat stats between battles.

#### Companions

Added companion framework.

Features:

* Companion class.
* Companion combat participation.
* Companion initiative support.
* Companion AI attack turns.
* Party-compatible turn queue architecture.

#### Technical

Added:

* Combatant class.
* Turn queue sorting.
* Multi-combatant battle support.
* Companion-ready combat architecture.
* Multi-enemy-ready victory checking.
* Combat log message system.
* Resource management helpers.
* Skill resource validation.
* Battle state tracking.
* Battle debugging utilities.

### Known Issues

* No target selection system.
* Combat currently assumes a primary enemy target.
* No companion command menu.
* No multiple-enemy encounters yet.
* No status effects.
* No magic spell system.
* No battle animations.
* No combat sound effects.
* No battle backgrounds.
* No inventory screen.
* No equipment screen.
* No character screen.
* No stat allocation UI.
* No save/load testing for combat.
* Enemy AI is extremely basic.

---

## [0.1.0] - Initial Prologue Prototype

Status: Playable

### Added

* Initial Ren'Py project setup.
* Core story premise established.
* Strategist protagonist introduced.
* Ember Hollow investigation scenario.
* Airship introduction sequence.
* Village arrival sequence.
* Investigation hub system.
* Burned Barn investigation.
* Witness interview investigation.
* Animal corpse investigation.
* Clue collection system.
* Clue review menu.
* Basic deduction system.
* Multiple investigation outcomes.

### Art

* Added airship background.
* Added village background.
* Added burned barn background.
* Added nighttime village background.

### Narrative

* Introduced Kingdom of Asteria.
* Introduced Ember Hollow.
* Established rumors of a dragon attack.
* Established the protagonist's role as a Strategic Investigator.
* Introduced evidence contradicting the dragon attack theory.
* Introduced the possibility of a larger conspiracy.

### Technical

* Added scene transitions.
* Added background image support.
* Added clue tracking functionality.
* Added deduction result checks.
* Added basic ending states.

### Known Issues

* No title screen.
* No save/load testing performed.
* Investigation UI is menu-based.
* No character sprites.
* No music or sound effects.
* No dragon encounter scene yet.
* No RPG progression system.
* No journal interface.

---

## Planned for 0.3.0

### Combat

* Multiple enemy encounters.
* Target selection system.
* Companion command system.
* Expanded enemy AI.
* Magic spell system.
* Status effects.
* Additional skills.

### Character Systems

* Character screen.
* Stat allocation UI.
* Inventory system.
* Equipment management screen.

### Audio & Visuals

* Combat backgrounds.
* Battle animations.
* Combat sound effects.
* Background music.

### Narrative

* First combat encounter integrated into story.
* Dragon-related enemy encounters.
* Expanded investigation-to-combat gameplay loop.
