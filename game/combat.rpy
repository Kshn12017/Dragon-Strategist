# ==================================================
# COMBAT STATE
# ==================================================

default current_enemy = None
default current_enemies = []

default battle_messages = []

default player_defending = False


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
            reference
        ):

            self.name = name

            self.agility = agility

            self.combatant_type = combatant_type

            self.reference = reference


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
        ) * 2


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

        return (
            store.agility
            + (store.luck // 2)
        )


    def get_crit_chance():

        return (
            5
            + (store.dexterity // 2)
            + (store.luck // 3)
        )


    def get_status_resistance():

        return store.resistance * 2


    def get_healing_power():

        return store.wisdom * 2


    def get_defend_reduction():

        return min(
            75,
            25 + (store.defense * 2)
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

    def roll_hit():

        chance = get_accuracy()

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

        store.player_hp += amount

        if store.player_hp > store.player_max_hp:

            store.player_hp = (
                store.player_max_hp
            )

        return amount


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

        refresh_player_stats()

        renpy.notify(
            "Level Up! +3 Stat Points"
        )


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
                combatant.agility,

            reverse=True
        )

init python:

    def build_turn_queue(enemies,companions):

        combatants = []

        player = Combatant(

            name="Player",

            agility=store.agility,

            combatant_type="player",

            reference=None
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

        # Keep store.current_enemy in sync for backward compatibility
        store.current_enemy = get_primary_enemy()

    def get_selected_enemy():

        # Return the explicitly selected enemy if alive, otherwise None
        if getattr(store, 'current_enemy', None) is None:
            return None

        if store.current_enemy and store.current_enemy.hp > 0:
            return store.current_enemy

        return None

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

        for enemy in enemies:
            enemy.reset()

        store.current_enemies = enemies

        # Backwards-compatibility: set current_enemy to primary
        store.current_enemy = get_primary_enemy()

        store.player_defending = False

        refresh_player_stats()
        
        store.player_hp = store.player_max_hp
        store.player_mp = store.player_max_mp
        store.player_stamina = store.player_max_stamina

        store.battle_active = True

        store.battle_messages = []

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

init python:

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

        check_battle_end()

        if not store.battle_active:
            return

        next_turn()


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

        damage = max(
            1,
            companion_actor.reference.attack
            - target.defense
        )

        target.hp -= damage

        if target.hp < 0:
            target.hp = 0

        update_primary_enemy()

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

        gain_exp(total_xp)

        store.battle_active = False

        add_battle_message(
            f"Victory! Gained {total_xp} XP."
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

    def calculate_physical_damage(
        attacker,
        target
    ):

        if attacker.combatant_type == "player":

            damage = (
                get_physical_damage()
                - target.defense
            )

        else:

            damage = (
                attacker.reference.attack
                - target.defense
            )

        return max(1, damage)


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

        damage = calculate_physical_damage(
            attacker,
            target
        )

        if roll_crit():

            damage *= 2

            add_battle_message(
                "Critical Hit!"
            )

        target.hp -= damage

        if target.hp < 0:
            target.hp = 0

        update_primary_enemy()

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

    def recover_resources(
        actor
    ):

        if actor.combatant_type == "player":

            store.player_stamina = min(
                store.player_max_stamina,
                store.player_stamina + 3
            )

            store.player_mp = min(
                store.player_max_mp,
                store.player_mp + 2
            )

            return

        enemy = actor.reference

        if enemy.enemy_type == "physical":

            enemy.stamina = min(
                enemy.max_stamina,
                enemy.stamina + 3
            )

        else:

            enemy.mp = min(
                enemy.max_mp,
                enemy.mp + 2
            )          


# ==================================================
# PLACEHOLDERS
# ==================================================

init python:

    def player_attack_action():

        if not is_player_turn():
            return

        target = get_selected_enemy() or get_primary_enemy()

        perform_attack(
            store.current_actor,
            target
        )


    def player_skill_action(skill):

        if not is_player_turn():
            return

        if not can_use_skill(skill):

            add_battle_message(
                "Not enough resources."
            )

            return

        spend_skill_cost(skill)


        target = get_selected_enemy() or get_primary_enemy()

        if target is None:
            add_battle_message("No target.")
            return

        damage = int(
            (
                get_physical_damage()
                * skill.power
            )
            - target.defense
        )

        damage = max(1, damage)

        target.hp -= damage

        if target.hp < 0:
            target.hp = 0

        update_primary_enemy()

        add_battle_message(
            f"You used {skill.name} and dealt {damage} damage to {target.name}."
        )

        end_turn()

        renpy.restart_interaction()


    def player_item_action(item):
        pass


    def defend_action():

        if not is_player_turn():
            return

        store.player_defending = True

        add_battle_message(
            "You take a defensive stance."
        )

        end_turn()

        renpy.restart_interaction()


    def enemy_turn():

        enemy_actor = (
            store.current_actor
        )

        # Choose a target among player and active companions

        def choose_enemy_target():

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

            if store.player_hp > 0:
                allies.append(_PlayerWrapper())

            for c in store.active_companions:
                if c.hp > 0:
                    allies.append(c)

            if not allies:
                return None

            return random.choice(allies)

        target = choose_enemy_target()

        if target is None:
            end_turn()
            renpy.restart_interaction()
            return

        damage = (
            enemy_actor.reference.attack
        )


        # Apply defend reduction only when targeting player
        if getattr(target, 'name', None) == 'Player' and store.player_defending:

            reduction = (
                get_defend_reduction()
            )

            damage = int(
                damage
                * (
                    1
                    - reduction / 100.0
                )
            )

            store.player_defending = False

        damage = max(1, damage)

        target.hp -= damage

        if target.hp < 0:
            target.hp = 0

        add_battle_message(
            f"{enemy_actor.name} "
            f"dealt {damage} damage to {target.name}."
        )

        recover_resources(
            enemy_actor
        )

        end_turn()

        renpy.restart_interaction()