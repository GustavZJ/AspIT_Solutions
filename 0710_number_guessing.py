""" Opgave "Number guessing"

Som altid skal du læse hele opgavebeskrivelsen omhyggeligt, før du begynder at løse opgaven.

Kopier denne fil til din egen løsningsmappe. Skriv din løsning ind i kopien.

--------

Opret et program, der spiller et gættespil med brugeren. Programmet fungerer på følgende måde:
    Forklar reglerne for brugeren.
    Generer tilfældigt et 4-cifret heltal.
    Bed brugeren om at gætte et 4-cifret tal.
    Hvert ciffer, som brugeren gætter korrekt i den rigtige position, tæller som en sort mønt.
    Hvert ciffer, som brugeren gætter korrekt, men i den forkerte position, tæller som en hvid mønt.
    Når brugeren har gættet, udskrives det, hvor mange sorte og hvide mønter gættet er værd.
    Lad brugeren gætte, indtil gættet er korrekt.
    Hold styr på antallet af gæt, som brugeren gætter i løbet af spillet, og print det ud til sidst.

--------

Hvis du går i stå, så spørg google, de andre elever, en AI eller læreren.

Når dit program er færdigt, skal du skubbe det til dit github-repository.
"""
import random

random_number = str(random.randint(1000, 9999))
attempts = 0
guess = None
print("A random number from 1000 thru 9999 has been generated, you need to guess it."
      "To Guess, enter a 4-digit number."
      "A correct number in the the correct postition, will give you a black coint."
      "A correct number in the incorrect postition will give you a white coin."
      "Use this to figure out the number in as few guesses as possible.")

while guess != random_number:
    guess = input("Please enter a 4-digit number: ")
    attempts += 1
    black_coins, white_coins = 0, 0

    for i, num in enumerate(guess):
        if num not in random_number:
            continue
        elif num == random_number[i]:
            black_coins += 1
        else:
            white_coins += 1
    print(f"Black Coins: {black_coins}, White Coins: {white_coins}")

print(f"Congrats! You correctly guessed the number! ({random_number}). It took you {attempts} attempt(s).")
