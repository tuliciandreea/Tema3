def afiseaza(tabla):
    print()
    for i in range(3):
        print(" ".join(tabla[i]))
    print()


def citeste_mutare(tabla, jucator):
    while True:
        try:
            linie = int(input(f"Jucator {jucator}, introdu linia (0-2): "))
            coloana = int(input(f"Jucator {jucator}, introdu coloana (0-2): "))

            if linie < 0 or linie > 2 or coloana < 0 or coloana > 2:
                print("Eroare: coordonatele trebuie sa fie intre 0 si 2.")
                continue

            if tabla[linie][coloana] != ".":
                print("Eroare: pozitia este deja ocupata.")
                continue

            return linie, coloana

        except ValueError:
            print("Eroare: trebuie sa introduci numere intregi.")


def stare_joc(tabla):
    for i in range(3):
        if tabla[i][0] == tabla[i][1] == tabla[i][2] != ".":
            return tabla[i][0]

    for j in range(3):
        if tabla[0][j] == tabla[1][j] == tabla[2][j] != ".":
            return tabla[0][j]

    if tabla[0][0] == tabla[1][1] == tabla[2][2] != ".":
        return tabla[0][0]

    if tabla[0][2] == tabla[1][1] == tabla[2][0] != ".":
        return tabla[0][2]

    for i in range(3):
        for j in range(3):
            if tabla[i][j] == ".":
                return "CONTINUA"

    return "EGAL"


def main():
    tabla = [["." for _ in range(3)] for _ in range(3)]
    jucator = "X"

    while True:
        afiseaza(tabla)
        linie, coloana = citeste_mutare(tabla, jucator)
        tabla[linie][coloana] = jucator

        stare = stare_joc(tabla)
        if stare != "CONTINUA":
            afiseaza(tabla)
            if stare == "EGAL":
                print("Jocul s-a terminat cu EGAL!")
            else:
                print(f"Jucatorul {stare} a castigat!")
            break

        jucator = "O" if jucator == "X" else "X"

main()
