init python:

    class PlayerCombatant:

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
        def mp(self):
            return store.player_mp

        @mp.setter
        def mp(self, value):
            store.player_mp = value


        @property
        def max_mp(self):
            return store.player_max_mp


        @property
        def agility(self):
            return store.agility


        @property
        def defense(self):
            return get_player_defense()


        @property
        def attack(self):
            return get_physical_damage()


    player_combatant = PlayerCombatant()