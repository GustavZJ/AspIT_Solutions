""" Øvelse: "Calculator"

Som altid, læs hele opgavebeskrivelsen omhyggeligt, før du begynder at løse opgaven.

Kopier denne fil til din egen løsningsmappe. Skriv din løsning i kopien.

-------

Opret et program, der fungerer som en simpel lommeregner. Programmet skal fungere som følger:
    1. Forklar brugeren hvordan man betjener programmet.
    2. Præsenter en menu med følgende muligheder:
        - Addition
        - Subtraktion
        - Multiplikation
        - Division
        - Afslut
    3. Bed brugeren om at vælge en mulighed fra menuen.
    4. Hvis brugeren vælger en aritmetisk operation, bed om to tal.
    5. Udfør den valgte operation og vis resultatet.
    6. Gentag processen, indtil brugeren vælger at afslutte.

-------

Hvis du går i stå, spørg Google, andre elever, en AI eller læreren.

Når dit program er færdigt, skub det til dit GitHub-repository.
"""

print("""Please select an option:
1: Addition
2: Subtraction
3: Multiplication
4: Divison
5: Quit""")
while True:
    action = input("Please select your option [1-5]: ")
    match action:
        case "1":
            numbers = input("Addition: Please enter 2 numbers: ").split()
            print(f"{int(numbers[0])} + {int(numbers[1])} = {int(numbers[0]) + int(numbers[1])}")
        case "2":
            numbers = input("Subtraction: Please enter 2 numbers: ").split()
            print(f"{int(numbers[0])} - {int(numbers[1])} = {int(numbers[0]) - int(numbers[1])}")
        case "3":
            numbers = input("Multiplication: Please enter 2 numbers: ").split()
            print(f"{int(numbers[0])} * {int(numbers[1])} = {int(numbers[0]) * int(numbers[1])}")
        case "4":
            numbers = input("Divison: Please enter 2 numbers: ").split()
            print(f"{int(numbers[0])} / {int(numbers[1])} = {int(numbers[0]) / int(numbers[1])}")
        case "5":
            exit()
        case _:
            print("Invalid input, please enter a valid input [1-5]")