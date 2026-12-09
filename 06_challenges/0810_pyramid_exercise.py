"""Opgave "Number pyramid"

Som altid skal du læse hele opgavebeskrivelsen omhyggeligt, før du begynder at løse opgaven.

--------

Denne øvelse er en valgfri udfordring for de fremragende programmører blandt jer.
Du behøver absolut ikke at løse denne øvelse for at fortsætte med succes.

Kopier denne fil til din egen løsningsmappe. Skriv din løsning ind i kopien.

Del 1:
    Se de første 93 sekunder af denne video: https://www.youtube.com/watch?v=NsjsLwYRW8o

Del 2:
    Skriv en funktion "pyramid", der producerer de tal, der er vist i videoen.
    Funktionen har en parameter "lines", der definerer, hvor mange talrækker der skal produceres.
    Funktionen udskriver tallene i hver række og også deres sum.

Del 3:
    I hovedprogrammet kalder du funktionen med fx 7 som argument.

Del 4:
    Tilføj en mere generel funktion pyramid2.
    Denne funktion har som andet parameter "firstline" en liste med pyramidens øverste rækkens tallene.

Del 5:
    I hovedprogrammet kalder du pyramid2 med fx 10 som det første argument
    og en liste med tal efter eget valg som andet argument.
    Afprøv forskellige lister som andet argument.

Hvis du ikke aner, hvordan du skal begynde, kan du åbne 0812_pyramid_help.py og starte derfra

--------

Hvis du går i stå, så spørg google, de andre elever, en AI eller læreren.

Når dit program er færdigt, skal du skubbe det til dit github-repository.
"""

def pyramid(lines):
    prime_pyramid = [[1, 1]]

    for i in range(lines):
        prime_pyramid.append(prime_pyramid[i].copy())
        index_offset = 0
        for l, num in enumerate(prime_pyramid[i][:len(prime_pyramid[i]) - 1]):
            if num + prime_pyramid[i][l + 1] == i + 2:
                prime_pyramid[i + 1].insert(l + 1 + index_offset, i + 2)
                index_offset += 1

    return prime_pyramid

def pyramid2(lines, first_line):
    prime_pyramid = [first_line]

    value_increase = prime_pyramid[0][0]
    for i in range(lines):
        prime_pyramid.append(prime_pyramid[i].copy())
        index_offset = 0
        for l, num in enumerate(prime_pyramid[i][:len(prime_pyramid[i]) - 1]):
            if num + prime_pyramid[i][l + 1] == i + 2:
                prime_pyramid[i + 1].insert(l + 1 + index_offset, i + 2)
                index_offset += 1

    return prime_pyramid

def print_pyramid(prime_pyramid):
    max_width = len(" ".join(map(str, prime_pyramid[-1])))

    for line in prime_pyramid:
        row = " ".join(map(str, line))
        print(row.center(max_width))
    print()


print_pyramid(pyramid(15))
print_pyramid(pyramid2(5, [3, 3]))
