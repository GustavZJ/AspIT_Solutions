"""
Opgave "Morris The Miner" (denne gang objekt orienteret)

Som altid skal du læse hele opgavebeskrivelsen omhyggeligt, før du begynder at løse opgaven.

Kopier denne fil til din egen løsningsmappe. Skriv din løsning ind i kopien.

Genbrug din oprindelige Morris-kode og omskriv den til en objektorienteret version.

Definer en klasse Miner med attributter som sleepiness, thirst osv.
og metoder som sleep, drink osv.
Opret Morris og initialiser hans attributter ved at kalde konstruktoren for Miner:
morris = Miner()

Hvis du går i stå, så spørg google, de andre elever, en AI eller læreren.

Når dit program er færdigt, skal du skubbe det til dit github-repository.
."""
class Morris:
    def __init__(self):
        self.sleepiness = 0
        self.thirst = 0
        self.hunger = 0
        self.gold = 0
        self.whisky = 0

    def __repr__(self) -> str:
        return f"""
        Morris stats:
        Sleepiness: {self.sleepiness}
        Hunger: {self.hunger}
        Thirst: {self.thirst}
        Gold: {self.gold}
        Whisky: {self.whisky}"""

    def sleep(self):
        if self.sleepiness < 10:
            self.sleepiness = 0
        else:
            self.sleepiness -= 10

        self.thirst -= 1
        self.hunger -= 1

    def eat(self):
        if self.gold < 2:
            print(f"You don't have enough gold to eat! Need 2, you have: {self.gold}")
            return

        if self.hunger < 20:
            self.hunger = 0
        else:
            self.hunger -= 20

        self.thirst -= 5
        self.gold -= 2
        self.sleepiness += 5

    def drink(self):
        if self.whisky < 1:
            print("You don't have any whisky!")
            return

        if self.thirst < 15:
            self.thirst = 0
        else:
            self.thirst -= 15

        self.whisky -= 1
        self.hunger -= 1
        self.sleepiness += 5

    def buy_whisky(self):
        if self.gold < 1:
            print(f"You don't have enough gold to buy whisky! Need 1, you have: {self.gold}")
            return
        if self.whisky == 10:
            print("You can't buy anymore whisky, you already have the max. amount (10)")
            return

        self.whisky += 1
        self.gold -= 1
        self.sleepiness += 5
        self.thirst += 1
        self.hunger += 1

    def mine(self):
        self.gold += 5
        self.sleepiness += 5
        self.thirst += 5
        self.hunger += 5

    def dead(self):
        return self.sleepiness >= 100 or self.thirst >= 100 or self.hunger >= 100


morris = Morris()

turn = 0
while not morris.dead() and turn < 1000:
    turn += 1
    if morris.thirst > 75 and morris.gold > 0 and morris.hunger < 85 and morris.sleepiness < 85:
        if morris.whisky == 0:
            morris.buy_whisky()
            print(f"Turn {turn}: Bought Whisky")
        else:
            morris.drink()
            print(f"Turn {turn}: Drank Whisky")
    elif morris.sleepiness >= 85:
        morris.sleep()
        print(f"Turn {turn}: Slept")
    elif morris.hunger >= 85 and morris.gold > 1:
        morris.eat()
        print(f"Turn {turn}: Ate")
    else:
        morris.mine()
        print(f"Turn {turn}: Mined")

if not morris.dead():
    print(f"""
    Morris survived {turn} days!
    {morris}""")
else:
    print(f"""
    Morris died on day {turn}!
    {morris}""")