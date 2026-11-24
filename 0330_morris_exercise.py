"""
Opgave "Morris the Miner":

Som altid skal du læse hele opgavebeskrivelsen omhyggeligt, før du begynder at løse opgaven.

Kopier denne fil til din egen løsningsmappe. Skriv din løsning ind i kopien.

-------

Udgangssituation:
Morris har egenskaberne sleepiness, thirst, hunger, whisky, gold.
Alle attributter har startværdien 0.

Regler:
Hvis sleepiness, thirst eller hunger kommer over 100, dør Morris.
Morris kan ikke opbevare mere end 10 flasker whisky.
Ingen attribut kan gå under 0.

Ved hver omgang kan Morris udføre præcis én af disse aktiviteter:
sleep:      sleepiness-=10, thirst+=1,  hunger+=1,  whisky+=0, gold+=0
mine:       sleepiness+=5,  thirst+=5,  hunger+=5,  whisky+=0, gold+=5
eat:        sleepiness+=5,  thirst-=5,  hunger-=20, whisky+=0, gold-=2
buy_whisky: sleepiness+=5,  thirst+=1,  hunger+=1,  whisky+=1, gold-=1
drink:      sleepiness+=5,  thirst-=15, hunger-=1,  whisky-=1, gold+=0

Din opgave:
Skriv et program, der giver Morris så meget guld som muligt på 1000 omgange.

Hvis du ikke har nogen idé om hvordan du skal begynde, så åbn 0332_morris_help.py og start derfra.

-------

Hvis du går i stå, så spørg google, de andre elever, en AI eller læreren.

Når dit program er færdigt, skal du skubbe det til dit github-repository.
Fortsæt derefter med den næste fil.
"""
from unicodedata import mirrored

morris = dict(sleep=0, hunger=0, thirst=0, whisky=0, gold=0)

def sleep():
    if morris["sleep"] < 10:
        morris["sleep"] = 0
    else:
        morris["sleep"] -= 10

    morris["thirst"] += 1
    morris["hunger"] += 1

def mine():
    morris["gold"] += 5
    morris["sleep"] += 5
    morris["thirst"] += 5
    morris["hunger"] += 5

def eat():
    if morris["hunger"] < 20:
        morris["hunger"] = 0
    else:
        morris["hunger"] -= 20

    morris["thirst"] -= 5
    morris["gold"] -= 2
    morris["sleep"] += 5

def buy_whiskey():
    if morris["whisky"] == 10:
        print("You can't buy anymore whiskey (Max. 10)")
        return
    morris["whisky"] += 1
    morris["gold"] -= 1
    morris["sleep"] += 5
    morris["thirst"] += 1
    morris["hunger"] += 1

def drink_whisky():
    if morris["whisky"] == 0:
        print("You don't have any whisky")
        return

    if morris["thirst"] < 15:
        morris["thist"] = 0
    else:
        morris["thirst"] -= 15

    morris["whisky"] -= 1
    morris["hunger"] -= 1
    morris["sleep"] += 5

def dead():
    return morris["sleep"] >= 100 or morris["thirst"] >= 100 or morris["hunger"] >= 100

turn = 0
while not dead() and turn < 1000:
    turn += 1
    if morris["thirst"] > 75 and morris["hunger"] < 80 and morris["sleep"] < 80:
            if morris["whisky"] == 0:
                buy_whiskey()
            else:
                drink_whisky()
    elif morris["sleep"] > 80:
        sleep()
    elif morris["hunger"] > 80:
        eat()
    else:
        mine()
    print(morris)

if not dead():
    print(f"""
    Morris survived 1000 days!
    Morris obtained {morris["gold"]} gold""")
else:
    print(f"""
    Morris died on day {turn}!
    Morris final stats:
    {morris}""")