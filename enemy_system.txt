markdown

# Dragon Strategist - Enemy System Design

## 1. Core Philosophy

Enemies share the player's combat framework, including HP, MP, Stamina, skills, cooldowns, elemental affinities, and status effects.

Bosses are exceptions: they have unlimited MP and Stamina to support mechanically complex encounters.

Difficulty should scale through:
- Higher levels and base stats.
- More diverse skills.
- Smarter AI decisions.
- Stronger elemental synergies.
- Additional combat mechanics rather than simple stat inflation.

## 2. Enemy Progression

Enemy strength is determined by Tier and Level.

| Tier | Level Range | Skills |
|---|---:|---:|
| Low | 1–30 | 2–3 |
| Mid | 31–60 | 3–4 |
| Endgame | 61–100 | 4–5 |

### World Scaling

Enemy levels depend on regional progression, not tier alone.

- **Early Game:** Low Tier enemies and bosses, levels 1–10.
- **Mid Game:** Higher-level Low Tier enemies and Mid Tier encounters.
- **Late Game:** Endgame enemies and bosses.

This allows existing enemy types to remain relevant in later regions.

## 3. Boss Progression

Bosses feature more complex skill combinations and encounter mechanics.

| Boss Tier | Skills |
|---|---:|
| Low | 5–6 |
| Mid | 6–7 |
| Endgame | 8–9 |

Boss encounters emphasize skill synergy and mechanics rather than individual attacks.

## 4. Enemy Archetypes

Enemies are primarily classified by element:

- Fire
- Water
- Earth
- Wind
- Nature
- Lightning
- Light
- Dark
- Ice

### Physical Archetype

Physical enemies do not use elemental magic. They specialize in:
- Weapons.
- Martial techniques.
- Physical abilities.

Physical is treated as an additional combat element, allowing it to interact with elemental weaknesses and resistances.

## 5. Resource System

### Regular Enemies

Use:
- HP
- MP
- Stamina

Skills consume MP and/or Stamina according to their costs.

### Bosses

- Unlimited MP and Stamina.
- No resource consumption restrictions.
- Designed around encounter mechanics rather than resource management.

### Basic Attacks

Every enemy has a Basic Attack.

- Costs no MP or Stamina.
- Restores approximately 5–10% MP or Stamina.
- Damage depends on enemy type.

Basic Attacks ensure enemies remain functional after exhausting their resources.

## 6. Enemy AI

Enemy AI uses weighted decision-making rather than pure randomness.

Each turn, available actions are evaluated according to priorities.

### Priority 1: Resource Recovery
- If MP falls below approximately 5–10%, prioritize MP recovery.
- Use recovery skills when available.
- Otherwise, use Basic Attacks to restore resources.

### Priority 2: Debuffs
- Prioritize applying available debuffs.
- Avoid reapplying debuffs already active on the player or companions.

### Priority 3: Offensive Skills
- Select offensive skills using weighted probabilities.
- Different skills have different usage weights to create varied but predictable behavior patterns.

### Basic Attack Fallback
When resources are insufficient:
- Use Basic Attack.
- Restore MP/Stamina.
- Resume normal skill usage when resources recover.

### MP Recovery Skills
Certain elemental enemies possess dedicated MP recovery abilities, allowing them to restore resources proactively instead of relying entirely on Basic Attacks.

## 7. Boss Elemental Shield System

Every boss possesses an elemental shield matching its primary element.

Examples:
- Fire Shield.
- Water Shield.
- Earth Shield.
- Nature Shield.

Shields have independent durability and interact with elemental attacks.

| Interaction | Result |
|---|---|
| Same Element | Reinforces or heals the shield. |
| Opposing Element | Deals bonus shield damage. |
| Neutral Element | Deals normal damage (1×). |

This encourages players to exploit elemental weaknesses instead of relying exclusively on raw damage.

## 8. Shared Skill System

Players and enemies should use the same skill definitions.

Benefits:
- Single source of truth for damage formulas and effects.
- Reduced code duplication.
- Easier balancing and maintenance.
- New skills can be assigned to enemy loadouts without duplicating implementations.

Enemy behavior should be controlled through AI logic and skill metadata, including:
- Role.
- Resource cost.
- Element.
- Priority.
- Tags.

Enemy-exclusive skills should only be created for unique mechanics that players cannot access.

## 9. Overall Design Goals

- **Early Game:** Introduce basic combat mechanics through straightforward enemies.
- **Mid Game:** Introduce stronger elemental interactions, improved AI, and varied skill combinations.
- **Late Game:** Deliver challenging encounters requiring elemental strategy, status management, and tactical decisions.

The system should remain expandable as new elements, skills, enemy types, and boss mechanics are introduced, without requiring major changes to the underlying combat framework.
