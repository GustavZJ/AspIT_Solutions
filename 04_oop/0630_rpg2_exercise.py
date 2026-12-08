"""opgave: Objektorienteret rollespil, afsnit 2 :

Som altid skal du læse hele øvelsesbeskrivelsen omhyggeligt, før du begynder at løse opgaven.

Byg videre på din løsning af afsnit 1.

Del 1:
    Opfind to nye klasser, som arver fra klassen Character. For eksempel Hunter og Magician.
    Dine nye klasser skal have deres egne ekstra metoder og/eller attributter.
    Måske overskriver de også metoder eller attributter fra klassen Character.

Del 2:
    Lad i hovedprogrammet objekter af dine nye klasser (dvs. rollespilfigurer) kæmpe mod hinanden,
    indtil den ene figur er død. Udskriv, hvad der sker under kampen.

I hver omgang bruger en figur en af sine evner (metoder). Derefter er det den anden figurs tur.
Det er op til dig, hvordan dit program i hver tur beslutter, hvilken evne der skal bruges.
Beslutningen kan f.eks. være baseret på tilfældighed eller på en smart strategi

Del 3:
    Hver gang en figur bruger en af sine evner, skal du tilføje noget tilfældighed til den anvendte evne.

Del 4:
    Lad dine figurer kæmpe mod hinanden 100 gange.
    Hold styr på resultaterne.
    Prøv at afbalancere dine figurers evner på en sådan måde, at hver figur vinder ca. halvdelen af kampene.

Hvis du går i stå, kan du spørge google, de andre elever, en AI eller læreren.

Når dit program er færdigt, skal du skubbe det til dit github-repository.
"""
import random


class Character:
    def __init__(self, name, max_health, attack_power, critical_chance):
        self.name = name
        self.max_health = max_health
        self.attack_power = attack_power
        self.critical_chance = critical_chance
        self._current_health = max_health
        self._applied_effects = []

    def __repr__(self) -> str:
        return (f"""Name: {self.name}
Health: {self._current_health} / {self.max_health}
Attack Power: {self.attack_power}
Critical Hit Chance: {self.critical_chance * 100}%
Effects: {self._applied_effects}""")

    def hit(self, other):
        if random.random() >= self.critical_chance:
            print(f"CRITICAL HIT! {self.name} hit {other.name} for {self.attack_power * 3} damage")
            other.get_hit(self.attack_power * 3)
        else:
            print(f"{self.name} hit {other.name} for {self.attack_power} damage")
            other.get_hit(self.attack_power)
        if other.is_dead():
            print(f"{self.name} killed {other.name}")

    def get_hit(self, attack_power):
        self._current_health -= attack_power

    def get_healed(self, heal_power):
        if self._current_health + heal_power > self.max_health:
            self._current_health = self.max_health
        else:
            self._current_health += heal_power

    def is_dead(self):
        if self._current_health <= 0:
            return True
        return False

    def handle_effects(self):
        for i, effect in enumerate(self._applied_effects):
            print(f"{self.name} {effect["name"]}s: Took {effect["damage"]} damage ({effect["duration"]} turn(s) left)")
            self.get_hit(effect["damage"])
            self._applied_effects[i]["duration"] -= 1
            if self._applied_effects[i]["duration"] == 0:
                self._applied_effects.remove(effect)

    def get_affected(self, other, effect):
        for applied_effect in self._applied_effects:
            if effect["name"] == applied_effect["name"]:
                print(f"{other.name} attempted to hit {self.name} with {effect["name"]}, but it is already affecting this character")
                return
        print(f"{other.name} hit {self.name} using the burn for {other.attack_power * 0.5} damage, aswell as applying the burn effect")
        self.get_hit(other.attack_power * 0.5)
        self._applied_effects.append(effect)

class Swordsman(Character):
    def __init__(self, name, max_health, attack_power, critical_chance):
        super().__init__(name, max_health, attack_power, critical_chance)

class Healer(Character):
    def __init__(self, name, max_health, heal_power, critical_chance):
        super().__init__(name, max_health, 0, critical_chance)
        self.heal_power = heal_power

    def __repr__(self) -> str:
        return (f"""Name: {self.name}
Health: {self._current_health} / {self.max_health}
Heal Power: {self.heal_power}
Critical Heal Change: {self.critical_chance * 100}%""")

    def heal(self, other):
        if random.random() >= self.critical_chance:
            print(f"CRITICAL SUCCESS: {self.name} healed {other.name} by {self.heal_power * 2} hp")
            other.get_healed(self.heal_power * 2)
        else:
            print(f"{self.name} healed {other.name} by {self.heal_power} hp")
            other.get_healed(self.heal_power)

class Magician(Character):
    def __init__(self, name, max_health, attack_power, critical_chance):
        super().__init__(name, max_health, attack_power, critical_chance)
        self._effects = [
            {
                "name": "Burn",
                "damage": self.attack_power * 0.5,
                "duration": 3,
                "critical_chance": self.critical_chance
            }
        ]

    def __repr__(self) -> str:
        return (f"""Name: {self.name}
Health: {self._current_health} / {self.max_health}
Effects: {self._effects}
Critical Heal Change: {self.critical_chance * 100}%""")

    def zap_attack(self, other):
        if random.random() <= self.critical_chance:
            print(f"CRITICAL HIT! {self.name} hit {other.name} using zap for {self.attack_power * 2} damage")
            other.get_hit(self.attack_power * 2)
        else:
            print(f"{self.name} hit {other.name} using zap for {self.attack_power} damage")
            other.get_hit(self.attack_power)

    def apply_effect(self, other):
        other.get_affected(self, random.choice(self._effects))

def take_turn(char, friendly_team, enemy_team):
    char.handle_effects()
    if isinstance(char, Swordsman):
        char.hit(random.choice(enemy_team))
    elif isinstance(char, Healer):
        char.heal(random.choice(friendly_team))
    elif isinstance(char, Magician):
        if random.random() <= 0.5:
            char.zap_attack(random.choice(enemy_team))
        else:
            char.apply_effect(random.choice(enemy_team))


rounds = 100
team_wins = [0, 0]

for current_round in range(rounds):
    print(f"Round {current_round + 1}")
    teams = [
        [
            Healer("Healer", 50, 10, 0.1),
            Swordsman("Swordsman", 75, 20, 0.1)
        ],
        [
            Swordsman("Swordsman", 110, 15, 0.1),
            Magician("Magician", 80, 15, 0.05)
        ]
    ]

    turn = 1
    while all(teams):
        for i, team in enumerate(teams):
            print(f"---Turn {turn}---")
            print(f"Team {i + 1}'s turn:")
            for character in team:
                take_turn(character, team, teams[(i + 1) % 2])
            for character in teams[(i + 1) % 2]:
                if character.is_dead():
                    teams[(i + 1) % 2].remove(character)

            if not teams[(i + 1) % 2]:
                print(f"Team {i + 1} has won round {current_round + 1}!")
                team_wins[i] += 1
                break
        turn += 1

print("End of game!")
print(f"Team 1 wins: {team_wins[0]}")
print(f"Team 2 wins: {team_wins[1]}")
