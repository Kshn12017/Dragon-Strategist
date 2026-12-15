# ==================================================
# COMBAT STATE
# ==================================================

default current_enemy = None
default current_enemies = []

default battle_messages = []

default player_defending = False

default battle_action_mode = "main"

default battle_menu_message = ""

default player_support_boost = 0

default battle_is_compulsory = False

default battle_selected_submenu = None

default player_known_skills = [power_strike, fireball]

default player_elemental_multipliers = {}
default player_status_effects = {}
default player_skill_cooldowns = {}


# ==================================================
# BATTLE ENGINE STATE
# ==================================================

default battle_active = False

default battle_combatants = []

default active_companions = []

default current_turn_index = 0

default current_actor = None


# ==================================================
# IMPORTS
# ==================================================

init python:

    import random


# ==================================================
# BATTLE LOG FUNCTION
# ==================================================
init python:

    def add_battle_message(message):

        store.battle_messages.append(message)

        if len(store.battle_messages) > 50:

            store.battle_messages.pop(0)

        renpy.restart_interaction()


# ==================================================
# COMBATANT WRAPPER
# ==================================================

init python:

    class Combatant:

        def __init__(
            self,
            name,
            agility,
            combatant_type,
            reference,
            initiative=None
        ):

            self.name = name

            self.agility = agility

            self.combatant_type = combatant_type

            self.reference = reference
            self.initiative = (
                agility if initiative is None else initiative
            )


# ==================================================
# DERIVED PLAYER STATS
# ==================================================

init python:

    def get_max_hp():

        return 100 + (store.constitution * 10)


    def get_max_mp():

        return 50 + (
            store.intelligence * 3
            + store.wisdom * 2
        )

    def get_max_stamina():

        return (
            50
            + store.constitution * 3
        )


    def get_physical_damage():

        weapon_bonus = 0

        weapon = store.equipment_slots["weapon"]

        if weapon:

            weapon_bonus += (
                weapon.strength
            )

        return (
            store.strength
            + weapon_bonus
            + store.player_support_boost
        ) * 2


    def get_player_defense():

        armor = store.equipment_slots.get("armor")
        accessory = store.equipment_slots.get("accessory")

        return (
            store.defense
            + getattr(armor, "defense", 0)
            + getattr(accessory, "defense", 0)
        )


    def get_magic_power():

        weapon_bonus = 0

        weapon = store.equipment_slots["weapon"]

        if weapon:

            weapon_bonus += (
                weapon.intelligence
            )

        return (
            store.intelligence
            + weapon_bonus
        ) * 2


    def get_accuracy():

        return min(
            95,
            int(
                60 + (
                    store.dexterity * 1.5
                )
            )
        )


    def get_evasion():

        return store.agility // 2


    def get_initiative():

        accessory = store.equipment_slots.get("accessory")
        luck = store.luck + getattr(accessory, "luck", 0)

        return (
            store.agility
            + (luck // 2)
        )


    def get_crit_chance():

        accessory = store.equipment_slots.get("accessory")
        luck = store.luck + getattr(accessory, "luck", 0)

        return (
            5
            + (store.dexterity // 2)
            + (luck // 3)
        )


    def get_status_resistance():

        armor = store.equipment_slots.get("armor")
        accessory = store.equipment_slots.get("accessory")

        return (
            store.resistance * 2
            + getattr(armor, "resistance", 0)
            + getattr(accessory, "resistance", 0)
        )


    def get_healing_power():

        return store.wisdom * 2


    def get_potion_heal_amount():

        return max(1, 10 + get_healing_power())


    def heal_player(amount):

        hp_before = store.player_hp
        store.player_hp = min(
            store.player_max_hp,
            store.player_hp + max(0, amount)
        )
        return store.player_hp - hp_before


    def get_defend_reduction():

        return min(
            75,
            25 + (get_player_defense() * 2)
        )


    def get_hp_regeneration():

        return max(
            1,
            store.constitution // 5
        )


# ==================================================
# PLAYER STAT REFRESH
# ==================================================

init python:

    def refresh_player_stats():

        store.player_max_hp = get_max_hp()

        store.player_max_mp = get_max_mp()

        store.player_max_stamina = get_max_stamina()
        store.player_support_boost = 0

        if store.player_hp > store.player_max_hp:
            store.player_hp = store.player_max_hp

        if store.player_mp > store.player_max_mp:
            store.player_mp = store.player_max_mp

        if store.player_stamina > store.player_max_stamina:
            store.player_stamina = store.player_max_stamina


# ==================================================
# COMBAT ROLLS
# ==================================================

init python:

    def roll_hit(attacker, target):

        if attacker.combatant_type == "player":
            accuracy = get_accuracy()
        else:
            accuracy = min(
                95,
                70 + attacker.agility
            )

        if getattr(target, "name", None) == "Player":
            evasion = get_evasion()
        else:
            evasion = max(
                0,
                getattr(target, "agility", 0) // 2
            )

        chance = max(5, min(95, accuracy - evasion))

        roll = random.randint(
            1,
            100
        )

        return roll <= chance


    def roll_crit():

        chance = get_crit_chance()

        roll = random.randint(
            1,
            100
        )

        return roll <= chance


# ==================================================
# REGENERATION
# ==================================================

init python:

    def regenerate_hp():

        amount = get_hp_regeneration()
        return heal_player(amount)


# ==================================================
# EXPERIENCE & LEVELING
# ==================================================

init python:

    def get_required_exp():

        return (
            store.player_level * 100
        )


    def gain_exp(amount):

        store.player_exp += amount

        while (
            store.player_exp
            >= get_required_exp()
        ):

            store.player_exp -= (
                get_required_exp()
            )

            level_up()


    def level_up():

        store.player_level += 1

        store.player_stat_points += 3

        learned_skills = learn_available_player_skills()

        refresh_player_stats()

        notification = "Level Up! +3 Stat Points"
        if learned_skills:
            learned_names = ", ".join(
                skill.name for skill in learned_skills
            )
            notification += f" | Learned: {learned_names}"

        renpy.notify(notification)


# ==================================================
# STAT ALLOCATION
# ==================================================

init python:

    def increase_stat(stat_name):

        if (
            store.player_stat_points
            <= 0
        ):
            return

        setattr(
            store,
            stat_name,
            getattr(
                store,
                stat_name
            ) + 1
        )

        store.player_stat_points -= 1

        refresh_player_stats()


# ==================================================
# RESOURCE COST HELPERS
# ==================================================
init python:

    def can_use_skill(skill):

        if (
            skill.resource_type
            == "stamina"
        ):

            return (
                store.player_stamina
                >= skill.cost
            )

        if (
            skill.resource_type
            == "mp"
        ):

            return (
                store.player_mp
                >= skill.cost
            )

        return False

    def get_actor_skill_cooldowns(actor):

        if actor is None:
            return {}

        if actor.combatant_type == "player":
            return player_skill_cooldowns

        cooldowns = getattr(
            actor.reference,
            "skill_cooldowns",
            None
        )
        if cooldowns is None:
            cooldowns = {}
            actor.reference.skill_cooldowns = cooldowns

        return cooldowns


    def get_player_skill_cooldown(skill):

        return player_skill_cooldowns.get(skill.name, 0)


    def can_use_player_skill(skill):

        return (
            can_use_skill(skill)
            and get_player_skill_cooldown(skill) == 0
        )


    def player_skill_cooldown_label(skill):

        remaining = get_player_skill_cooldown(skill)
        if remaining > 0:
            return f" (Cooldown: {remaining})"

        return ""

    def get_player_skills():

        skills = []

        if basic_attack is not None:
            skills.append(basic_attack)

        for skill in store.player_known_skills:
            if skill is not None and skill not in skills:
                skills.append(skill)

        return skills

    def learn_player_skill(skill):

        if skill is None or skill in store.player_known_skills:
            return False

        store.player_known_skills.append(skill)
        return True


    def learn_available_player_skills():

        learned = []
        for skill in player_skill_catalog:
            if (
                skill.unlock_level <= store.player_level
                and learn_player_skill(skill)
            ):
                learned.append(skill)

        return learned

init python:

    def spend_skill_cost(skill):

        if (
            skill.resource_type
            == "stamina"
        ):

            store.player_stamina -= (
                skill.cost
            )

        elif (
            skill.resource_type
            == "mp"
        ):

            store.player_mp -= (
                skill.cost
            )

# ==================================================
# INITIATIVE
# ==================================================

init python:

    def is_ally(actor):

        return (

            actor.combatant_type
            in [
                "player",
                "companion"
            ]
        )

init python:

    def determine_turn_order(
        combatants
    ):

        return sorted(

            combatants,

            key=lambda combatant:
                getattr(combatant, "initiative", combatant.agility),

            reverse=True
        )

init python:

    def build_turn_queue(enemies,companions):

        combatants = []

        player = Combatant(

            name="Player",

            agility=store.agility,

            combatant_type="player",

            reference=None,

            initiative=get_initiative()
        )

        combatants.append(player)

        for companion in companions:

            combatants.append(

                Combatant(

                    name=companion.name,

                    agility=companion.agility,

                    combatant_type="companion",

                    reference=companion
                )
            )

        for enemy in enemies:

            combatants.append(

                Combatant(

                    name=enemy.name,

                    agility=enemy.agility,

                    combatant_type="enemy",

                    reference=enemy
                )
            )

        store.battle_combatants = (

            determine_turn_order(
                combatants
            )
        )

        add_battle_message(
            "Turn Order:"
        )

        for combatant in store.battle_combatants:

            add_battle_message(
                f"{combatant.name} "
                f"(AGI {combatant.agility})"
            )

        store.current_turn_index = 0

    def get_primary_enemy():

        # Return the first alive enemy from the current_enemies list
        for e in store.current_enemies:
            if e.hp > 0:
                return e

        return None

    def update_primary_enemy():

        # Preserve a valid selected target; replace it only when defeated.
        if (
            store.current_enemy is None
            or store.current_enemy.hp <= 0
        ):
            store.current_enemy = get_primary_enemy()

    def get_selected_enemy():

        # Return the explicitly selected enemy if alive, otherwise None
        if getattr(store, 'current_enemy', None) is None:
            return None

        if store.current_enemy and store.current_enemy.hp > 0:
            return store.current_enemy

        return None

    def reset_battle_action_menu():

        store.battle_action_mode = "main"
        store.battle_menu_message = ""

    def set_battle_action_mode(mode):

        store.battle_action_mode = mode
        store.battle_menu_message = ""

    def list_alive_enemies():

        return [e for e in store.current_enemies if e.hp > 0]


    def select_enemy_by_index(index):

        # Select an enemy from the current_enemies list by index
        if index < 0 or index >= len(store.current_enemies):
            return

        store.current_enemy = store.current_enemies[index]

        # If selected enemy is dead, pick the next alive
        if store.current_enemy.hp <= 0:
            update_primary_enemy()

# ==================================================
# BATTLE INITIALIZATION
# ==================================================

init python:

    def start_battle(enemies):

        # Accept either a single Enemy or a list of Enemy
        if not isinstance(enemies, list):
            enemies = [enemies]

        enemies = [
            enemy for enemy in enemies
            if enemy is not None and hasattr(enemy, "reset")
        ]

        if not enemies:
            store.current_enemies = []
            store.current_enemy = None
            store.battle_combatants = []
            store.current_actor = None
            store.battle_active = False
            store.battle_messages = []
            add_battle_message("No valid enemies to start battle.")
            return False

        for enemy in enemies:
            enemy.reset()

        learn_available_player_skills()

        store.current_enemies = enemies

        # Backwards-compatibility: set current_enemy to primary
        store.current_enemy = get_primary_enemy()

        store.player_defending = False
        player_status_effects.clear()
        player_skill_cooldowns.clear()

        for companion in store.active_companions:
            companion.status_effects = {}

        refresh_player_stats()
        
        store.player_hp = store.player_max_hp
        store.player_mp = store.player_max_mp
        store.player_stamina = store.player_max_stamina

        store.battle_active = True

        store.battle_messages = []
        store.battle_action_mode = "main"
        store.battle_menu_message = ""
        store.player_support_boost = 0
        store.battle_is_compulsory = False

        build_turn_queue(store.current_enemies,active_companions)

        # Announce enemies
        if len(store.current_enemies) == 1:
            add_battle_message(
                f"{store.current_enemies[0].name} appeared!"
            )
        else:
            names = ", ".join([e.name for e in store.current_enemies])
            add_battle_message(
                f"{names} appeared!"
            )

        start_first_turn()


# ==================================================
# TURNS
# ==================================================

init python:

    def start_first_turn():

        if not store.battle_combatants:
            return

        store.current_actor = (
            store.battle_combatants[0]
        )

        update_turn_message()

        if store.current_actor.combatant_type == "player":
            begin_player_turn()

        if store.current_actor.combatant_type == "enemy":
            enemy_turn()
        elif store.current_actor.combatant_type == "companion":
            companion_turn()

init python:

    def begin_player_turn():

        store.player_defending = False
        regenerated = regenerate_hp()
        if regenerated > 0:
            add_battle_message(
                f"Regenerated {regenerated} HP."
            )

    def update_turn_message():

        actor = store.current_actor

        if actor is None:
            return

        if actor.combatant_type == "player":

            add_battle_message(
                "Your turn."
            )

        else:

            add_battle_message(
                f"{actor.name}'s turn."
            )


init python:

    def next_turn():

        if not store.battle_active:
            return

        while True:

            store.current_turn_index += 1

            if (
                store.current_turn_index
                >= len(
                    store.battle_combatants
                )
            ):

                store.current_turn_index = 0

            actor = (
                store.battle_combatants[
                    store.current_turn_index
                ]
            )

            if actor.combatant_type == "player":

                if store.player_hp > 0:
                    break

            else:

                if actor.reference.hp > 0:
                    break

        store.current_actor = actor

        update_turn_message()

        if actor.combatant_type == "player":
            begin_player_turn()

        if (
            store.current_actor
            .combatant_type
            == "enemy"
        ):

            enemy_turn()

        elif (

            store.current_actor
            .combatant_type
            == "companion"
        ):

            companion_turn()


init python:

    def end_turn():

        tick_actor_status_effects(store.current_actor)
        tick_actor_skill_cooldowns(store.current_actor)

        check_battle_end()

        if not store.battle_active:
            return

        next_turn()


    def get_actor_status_effects(actor):

        if actor is None:
            return {}

        if actor.combatant_type == "player":
            return player_status_effects

        statuses = getattr(actor.reference, "status_effects", None)
        if statuses is None:
            statuses = {}
            actor.reference.status_effects = statuses

        return statuses


    def tick_actor_skill_cooldowns(actor):

        cooldowns = get_actor_skill_cooldowns(actor)
        expired = []

        for skill_name in list(cooldowns):
            cooldowns[skill_name] -= 1
            if cooldowns[skill_name] <= 0:
                expired.append(skill_name)

        for skill_name in expired:
            del cooldowns[skill_name]


    def start_actor_skill_cooldown(actor, skill):

        if skill.cooldown <= 0:
            return

        cooldowns = get_actor_skill_cooldowns(actor)
        cooldowns[skill.name] = skill.cooldown + 1


    def get_target_status_effects(target):

        statuses = getattr(target, "status_effects", None)
        if statuses is None:
            statuses = {}
            target.status_effects = statuses

        return statuses


    def has_status_effect(target, effect_name):

        return effect_name in get_target_status_effects(target)


    def apply_skill_status(target, skill):

        if not skill.status_effect:
            return False

        statuses = get_target_status_effects(target)
        if skill.status_effect in statuses:
            return False

        resistance = max(
            0,
            min(95, getattr(target, "status_resistance", 0))
        )
        if resistance and random.randint(1, 100) <= resistance:
            add_battle_message(
                f"{target.name} resisted {skill.status_effect}."
            )
            return False

        statuses[skill.status_effect] = {
            "duration": max(1, skill.status_duration),
            "magnitude": skill.status_magnitude,
        }

        add_battle_message(
            f"{target.name} is affected by {skill.status_effect}."
        )
        return True


    def tick_actor_status_effects(actor):

        statuses = get_actor_status_effects(actor)
        expired = []

        for effect_name, effect in statuses.items():
            if effect_name == "bleed":
                if actor.combatant_type == "player":
                    max_hp = store.player_max_hp
                    store.player_hp = max(
                        0,
                        store.player_hp
                        - max(1, int(max_hp * effect["magnitude"]))
                    )
                    damage = max(1, int(max_hp * effect["magnitude"]))
                else:
                    target = actor.reference
                    max_hp = target.max_hp
                    damage = max(1, int(max_hp * effect["magnitude"]))
                    target.hp = max(0, target.hp - damage)

                add_battle_message(
                    f"Bleed deals {damage} damage to {actor.name}."
                )

            effect["duration"] -= 1
            if effect["duration"] <= 0:
                expired.append(effect_name)

        for effect_name in expired:
            del statuses[effect_name]
            add_battle_message(
                f"{actor.name} is no longer affected by {effect_name}."
            )


    def get_actor_attack_power(actor, element="physical"):

        if actor.combatant_type == "player":
            if element == "physical":
                base_attack = get_physical_damage()
            else:
                base_attack = get_magic_power()
        else:
            base_attack = actor.reference.attack

        attack_down = get_actor_status_effects(actor).get("attack_down")
        if attack_down:
            base_attack *= 1.0 - attack_down["magnitude"]

        return max(1, int(base_attack))


    def get_target_defense(target):

        defense = target.defense
        defense_down = get_target_status_effects(target).get("defense_down")
        if defense_down:
            defense *= 1.0 - defense_down["magnitude"]

        return max(0, int(defense))


init python:

    def companion_turn():

        companion_actor = (
            store.current_actor
        )


        # Prefer explicitly selected enemy, then primary. If none, pick any alive enemy.
        target = get_selected_enemy() or get_primary_enemy()

        if target is None:
            alive = list_alive_enemies()
            if alive:
                target = alive[0]
            else:
                end_turn()
                renpy.restart_interaction()
                return

        if not roll_hit(companion_actor, target):
            add_battle_message(
                f"{companion_actor.name}'s attack missed {target.name}."
            )
            end_turn()
            renpy.restart_interaction()
            return

        damage = calculate_physical_damage(
            companion_actor,
            target
        )
        damage = apply_elemental_multiplier(
            damage,
            target,
            basic_attack.element
        )

        if damage > 0:
            target.hp -= damage

        if target.hp < 0:
            target.hp = 0

        update_primary_enemy()

        if damage > 0:
            add_battle_message(
                f"{companion_actor.name} "
                f"dealt {damage} damage "
                f"to {target.name}."
            )

        end_turn()

        renpy.restart_interaction()

# ==================================================
# BATTLE END CHECK
# ==================================================

init python:

    def check_battle_end():

        enemies_alive = [
            e for e in store.current_enemies if e.hp > 0
        ]

        if len(enemies_alive) == 0:

            battle_victory()

            return

        if store.player_hp <= 0:

            battle_defeat()

            return


# ==================================================
# BATTLE OUTCOME
# ==================================================

init python:

    def battle_victory():

        # Sum XP rewards from all defeated enemies
        total_xp = sum(e.xp_reward for e in store.current_enemies)
        total_gold = sum(e.gold_reward for e in store.current_enemies)

        gain_exp(total_xp)
        award_gold(total_gold)

        for enemy in store.current_enemies:
            award_enemy_loot(enemy)

        store.battle_active = False

        add_battle_message(
            f"Victory! Gained {total_xp} XP and {total_gold} Gold."
        )


    def award_enemy_loot(enemy):

        level_bonus = min(
            0.2,
            max(0, enemy.level - 1) * 0.002
        )
        quantity_bonus = max(0, (enemy.level - 1) // 30)

        for drop in enemy.loot_table:
            chance = min(0.95, drop["chance"] + level_bonus)
            if random.random() > chance:
                continue

            minimum = max(1, drop["min"])
            maximum = max(minimum, drop["max"])
            quantity = random.randint(minimum, maximum) + quantity_bonus

            for _ in range(quantity):
                add_item(drop["item"])

            add_battle_message(
                f"Loot: {drop['item'].name} x{quantity}."
            )


init python:

    def battle_defeat():

        store.battle_active = False

        add_battle_message(
            "Defeat..."
        )


# ==================================================
# UI HELPER FUNCTION
# ==================================================

init python:

    def is_player_turn():

        if store.current_actor is None:
            return False

        return (
            store.current_actor
            .combatant_type
            == "player"
        )


# ==================================================
# TARGET HELPER
# ==================================================

init python:

    def get_player_target():

        return "player"


    def get_enemy_target():

        return get_primary_enemy()


# ==================================================
# DAMAGE CALCULATION
# ==================================================

init python:

    def apply_elemental_multiplier(damage, target, element):

        multipliers = getattr(
            target,
            "elemental_multipliers",
            {}
        )
        damage = max(
            1,
            int(damage * multipliers.get(element, 1.0))
        )

        if not getattr(target, "is_boss", False):
            return damage

        shield = target.shield_durability
        if shield <= 0:
            return damage

        if element == target.shield_element:
            target.shield_durability = min(
                target.max_shield_durability,
                shield + damage
            )
            add_battle_message(
                f"{target.name}'s {target.shield_element} shield is reinforced."
            )
            return 0

        shield_damage = damage
        if elemental_opposites.get(target.shield_element) == element:
            shield_damage *= 2

        target.shield_durability = max(
            0,
            shield - shield_damage
        )

        if target.shield_durability == 0:
            add_battle_message(
                f"{target.name}'s {target.shield_element} shield breaks!"
            )
        else:
            add_battle_message(
                f"{target.name}'s shield absorbs the attack. "
                f"Shield: {target.shield_durability}/"
                f"{target.max_shield_durability}."
            )

        return 0

    def calculate_physical_damage(
        attacker,
        target
    ):

        if attacker.combatant_type == "player":

            damage = (
                get_actor_attack_power(attacker)
                - get_target_defense(target)
            )

        else:

            damage = (
                get_actor_attack_power(attacker)
                - get_target_defense(target)
            )

        return max(1, damage)


    def mitigate_player_defend_damage(attacker, target, damage):

        if (
            attacker.combatant_type != "enemy"
            or getattr(target, "name", None) != "Player"
            or not store.player_defending
        ):
            return damage

        reduction = get_defend_reduction()
        store.player_defending = False

        return max(
            0,
            int(damage * (1 - reduction / 100.0))
        )


# ==================================================
# CORE ATTACK ACTION
# ==================================================

init python:

    def perform_attack(
        attacker,
        target
    ):

        if target is None:
            add_battle_message("No target.")
            return

        if not roll_hit(attacker, target):
            add_battle_message(
                f"{attacker.name}'s attack missed {target.name}."
            )
            recover_resources(attacker)
            end_turn()
            renpy.restart_interaction()
            return

        damage = calculate_physical_damage(
            attacker,
            target
        )

        if roll_crit():

            damage *= 2

            add_battle_message(
                "Critical Hit!"
            )

        damage = apply_elemental_multiplier(
            damage,
            target,
            basic_attack.element
        )

        damage = mitigate_player_defend_damage(
            attacker,
            target,
            damage
        )

        if damage > 0:
            target.hp -= damage

        if target.hp < 0:
            target.hp = 0

        update_primary_enemy()

        if damage > 0:
            add_battle_message(
                f"{attacker.name} "
                f"dealt {damage} damage "
                f"to {target.name}."
            )

        recover_resources(attacker)

        end_turn()

        renpy.restart_interaction()

# ==================================================
# RESORCE RECOVERY
# ==================================================

init python:

    def recover_resources(actor, skill=None):

        if skill is None or not skill.is_basic_attack:
            return

        if actor.combatant_type == "player":
            store.player_stamina = min(
                store.player_max_stamina,
                store.player_stamina
                + max(1, int(store.player_max_stamina * 0.1))
            )
            return

        enemy = actor.reference

        if enemy.is_boss:
            return

        if enemy.enemy_type == "physical":
            enemy.stamina = min(
                enemy.max_stamina,
                enemy.stamina + max(1, int(enemy.max_stamina * 0.1))
            )
        else:
            enemy.mp = min(
                enemy.max_mp,
                enemy.mp + max(1, int(enemy.max_mp * 0.1))
            )


    def spend_actor_skill_cost(actor, skill):

        if actor.combatant_type == "player":
            spend_skill_cost(skill)
            return

        enemy = actor.reference

        if enemy.is_boss:
            return

        if skill.resource_type == "stamina":
            enemy.stamina = max(
                0,
                enemy.stamina - skill.cost
            )

        elif skill.resource_type == "mp":
            enemy.mp = max(
                0,
                enemy.mp - skill.cost
            )


    def apply_skill_to_target(actor, skill, target):

        if target is None:
            return None

        spend_actor_skill_cost(actor, skill)

        if skill.resource_recovery > 0:
            if actor.combatant_type == "player":
                if skill.resource_type == "stamina":
                    store.player_stamina = min(
                        store.player_max_stamina,
                        store.player_stamina + skill.resource_recovery
                    )
                elif skill.resource_type == "mp":
                    store.player_mp = min(
                        store.player_max_mp,
                        store.player_mp + skill.resource_recovery
                    )
            else:
                enemy = actor.reference
                if skill.resource_type == "stamina":
                    enemy.stamina = min(
                        enemy.max_stamina,
                        enemy.stamina + skill.resource_recovery
                    )
                elif skill.resource_type == "mp":
                    enemy.mp = min(
                        enemy.max_mp,
                        enemy.mp + skill.resource_recovery
                    )

        if skill.power <= 0:
            start_actor_skill_cooldown(actor, skill)
            return 0

        if not roll_hit(actor, target):
            add_battle_message(
                f"{actor.name}'s {skill.name} missed {target.name}."
            )
            start_actor_skill_cooldown(actor, skill)
            return 0

        damage = int(
            get_actor_attack_power(actor, skill.element)
            * skill.power
            - get_target_defense(target)
        )

        damage = apply_elemental_multiplier(
            max(1, damage),
            target,
            skill.element
        )
        damage = mitigate_player_defend_damage(
            actor,
            target,
            damage
        )

        if damage > 0:
            target.hp -= damage

            apply_skill_status(target, skill)

        start_actor_skill_cooldown(actor, skill)

        if target.hp < 0:
            target.hp = 0

        return damage


# ==================================================
# PLACEHOLDERS
# ==================================================

init python:

    def player_attack_action():

        if not is_player_turn():
            return

        target = get_selected_enemy() or get_primary_enemy()

        reset_battle_action_menu()

        perform_attack(
            store.current_actor,
            target
        )


    def player_skill_action(skill):

        if not is_player_turn():
            return

        if not can_use_player_skill(skill):

            if get_player_skill_cooldown(skill) > 0:
                add_battle_message(
                    f"{skill.name} is on cooldown."
                )
                renpy.restart_interaction()
                return

            add_battle_message(
                "Not enough resources."
            )

            return

        target = get_selected_enemy() or get_primary_enemy()

        if target is None:
            add_battle_message("No target.")
            return

        damage = apply_skill_to_target(
            store.current_actor,
            skill,
            target
        )

        if damage is None:
            add_battle_message("No target.")
            return

        update_primary_enemy()

        set_battle_action_mode("act")

        if skill.power <= 0 and skill.resource_recovery > 0:
            add_battle_message(
                f"You used {skill.name} to recover resources."
            )
        elif damage > 0:
            add_battle_message(
                f"You used {skill.name} and dealt {damage} damage to {target.name}."
            )

        recover_resources(store.current_actor, skill)

        end_turn()

        renpy.restart_interaction()


    def player_item_action(item):

        if not is_player_turn():
            return

        if not has_item(item):
            add_battle_message("You do not have that item.")
            reset_battle_action_menu()
            renpy.restart_interaction()
            return

        if isinstance(item, Consumable):
            recovered = consume_health_potion(item)
            if recovered is None:
                add_battle_message(
                    f"{item.name} has no battle effect yet."
                )
                reset_battle_action_menu()
                renpy.restart_interaction()
                return
            if recovered == 0:
                add_battle_message("Your HP is already full.")
                reset_battle_action_menu()
                renpy.restart_interaction()
                return

            add_battle_message(
                f"You drank a Health Potion and recovered {recovered} HP."
            )
        else:
            add_battle_message("That item cannot be used in battle.")
            reset_battle_action_menu()
            renpy.restart_interaction()
            return

        reset_battle_action_menu()

        end_turn()

        renpy.restart_interaction()


    def defend_action():

        if not is_player_turn():
            return

        reset_battle_action_menu()

        store.player_defending = True

        add_battle_message(
            "You take a defensive stance."
        )

        end_turn()

        renpy.restart_interaction()


    def player_heal_action():

        if not is_player_turn():
            return

        potion = None

        for item in inventory:
            if isinstance(item, Consumable) and item.name == "Health Potion":
                potion = item
                break

        if potion is None:
            add_battle_message("You have no Health Potion.")
            reset_battle_action_menu()
            renpy.restart_interaction()
            return

        recovered = consume_health_potion(potion)

        if recovered == 0:
            add_battle_message("Your HP is already full.")
            reset_battle_action_menu()
            renpy.restart_interaction()
            return

        if recovered is None:
            add_battle_message("You do not have a usable Health Potion.")
            reset_battle_action_menu()
            renpy.restart_interaction()
            return

        reset_battle_action_menu()

        add_battle_message(
            f"You drank a Health Potion and recovered {recovered} HP."
        )

        end_turn()

        renpy.restart_interaction()


    def player_support_action():

        if not is_player_turn():
            return

        store.player_support_boost += 2

        reset_battle_action_menu()

        add_battle_message("You focus your stance and gain +2 support power.")

        end_turn()

        renpy.restart_interaction()


    def player_talk_action(dialogue_type):

        if not is_player_turn():
            return

        reset_battle_action_menu()

        if dialogue_type == "threaten":
            add_battle_message("You threaten the enemies and gain no advantage.")
        elif dialogue_type == "taunt":
            add_battle_message("You taunt the enemies, but they only grow angrier.")
        else:
            add_battle_message("You try to reason with them, but they refuse to listen.")

        end_turn()

        renpy.restart_interaction()


    def player_flee_action():

        if not is_player_turn():
            return

        reset_battle_action_menu()

        if battle_is_compulsory:
            add_battle_message("You cannot flee this encounter.")
            renpy.restart_interaction()
            return

        if random.random() < 0.6:
            store.battle_active = False
            add_battle_message("You escaped the battle.")
            renpy.restart_interaction()
            return

        add_battle_message("You failed to escape.")

        end_turn()

        renpy.restart_interaction()


    def player_surrender_action():

        if not is_player_turn():
            return

        reset_battle_action_menu()

        if battle_is_compulsory:
            battle_defeat()
            renpy.restart_interaction()
            return

        store.battle_active = False
        add_battle_message("You surrendered and ended the battle.")
        renpy.restart_interaction()


    def enemy_turn():

        enemy_actor = (
            store.current_actor
        )

        # Choose a target among player and active companions

        def get_enemy_targets():

            allies = []

            # lightweight player wrapper to avoid module imports
            class _PlayerWrapper:
                @property
                def name(self):
                    return "Player"

                @property
                def hp(self):
                    return store.player_hp

                @hp.setter
                def hp(self, value):
                    store.player_hp = value

                @property
                def max_hp(self):
                    return store.player_max_hp

                @property
                def defense(self):
                    return get_player_defense()

                @property
                def elemental_multipliers(self):
                    return player_elemental_multipliers

                @property
                def status_effects(self):
                    return player_status_effects

                @property
                def status_resistance(self):
                    return get_status_resistance()

            if store.player_hp > 0:
                allies.append(_PlayerWrapper())

            for c in store.active_companions:
                if c.hp > 0:
                    allies.append(c)

            return allies


        def choose_enemy_target(preferred_effect=None):

            allies = get_enemy_targets()
            if preferred_effect:
                untreated_allies = [
                    ally for ally in allies
                    if not has_status_effect(ally, preferred_effect)
                ]
                if untreated_allies:
                    allies = untreated_allies

            if not allies:
                return None

            weights = []
            for ally in allies:
                max_hp = max(1, getattr(ally, "max_hp", ally.hp))
                health_ratio = max(0.0, min(1.0, ally.hp / float(max_hp)))
                weight = 1 + int((1.0 - health_ratio) * 4)
                if has_status_effect(ally, "defense_down"):
                    weight *= 3
                weights.append(weight)

            return random.choices(
                allies,
                weights=weights,
                k=1
            )[0]

        target = choose_enemy_target()

        if target is None:
            end_turn()
            renpy.restart_interaction()
            return

        available_skills = []

        enemy = enemy_actor.reference

        for skill in enemy.skills:
            if enemy.skill_cooldowns.get(skill.name, 0) > 0:
                continue

            if enemy.is_boss:
                available_skills.append(skill)
            elif skill.resource_type == "stamina":
                if skill.cost <= enemy.stamina:
                    available_skills.append(skill)
            elif skill.resource_type == "mp":
                if skill.cost <= enemy.mp:
                    available_skills.append(skill)

        if not available_skills:
            skill = enemy_actor.reference.basic_attack_skill or basic_attack
        else:
            recovery_skills = []

            if not enemy.is_boss:
                for candidate in available_skills:
                    if candidate.resource_recovery <= 0:
                        continue

                    if candidate.resource_type == "mp":
                        current_resource = enemy.mp
                        max_resource = enemy.max_mp
                    elif candidate.resource_type == "stamina":
                        current_resource = enemy.stamina
                        max_resource = enemy.max_stamina
                    else:
                        continue

                    if current_resource <= max(
                        1,
                        int(max_resource * 0.1)
                    ):
                        recovery_skills.append(candidate)

            if recovery_skills:
                skill = recovery_skills[0]
            else:
                debuff_skills = [
                    candidate for candidate in available_skills
                    if candidate.status_effect
                    and any(
                        not has_status_effect(ally, candidate.status_effect)
                        for ally in get_enemy_targets()
                    )
                ]

                if debuff_skills:
                    weights = [
                        max(1, candidate.ai_weight)
                        for candidate in debuff_skills
                    ]
                    skill = random.choices(
                        debuff_skills,
                        weights=weights,
                        k=1
                    )[0]
                    target = choose_enemy_target(skill.status_effect)
                else:
                    offensive_skills = [
                    candidate for candidate in available_skills
                        if candidate.power > 0
                    ]

                    if not offensive_skills:
                        skill = enemy.basic_attack_skill or basic_attack
                    else:
                        weights = [
                            max(1, candidate.ai_weight)
                            for candidate in offensive_skills
                        ]
                        skill = random.choices(
                            offensive_skills,
                            weights=weights,
                            k=1
                        )[0]

        damage = apply_skill_to_target(
            enemy_actor,
            skill,
            target
        )

        if damage is None:
            end_turn()
            renpy.restart_interaction()
            return

        if target.hp < 0:
            target.hp = 0

        if skill.power <= 0 and skill.resource_recovery > 0:
            add_battle_message(
                f"{enemy_actor.name} used {skill.name} to recover resources."
            )
        elif damage > 0:
            add_battle_message(
                f"{enemy_actor.name} used {skill.name} and dealt {damage} damage to {target.name}."
            )
            if has_status_effect(target, "defense_down"):
                add_battle_message(
                    f"{enemy_actor.name} exploits the opening!"
                )

        recover_resources(
            enemy_actor,
            skill
        )

        end_turn()

        renpy.restart_interaction()