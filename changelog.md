# Dragon Strategist - Changelog

All notable changes to this project will be documented in this file.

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
