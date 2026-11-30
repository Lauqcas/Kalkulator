tall1 = input("Skriv inn første tall")
operator = input("+, -, *, /, **")
tall2 = input("Skirv inn andre tall")

if operator == "+":
    resultat = int(tall1) + int(tall2)
    print(resultat)

if operator == "-":
    resultat = int(tall1) - int(tall2)
    print(resultat)

if operator == "*":
    resultat = int(tall1) * int(tall2)
    print(resultat)

if operator == "/":
    resultat = int(tall1) / int(tall2)
    print(resultat)

if operator == "**":
    resultat = int(tall1) ** int(tall2)
    print(resultat)