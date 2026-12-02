svar = "ja"
while svar == ("ja"):

    tall1 = float(input("Skriv inn første tall"))
    operator = input("+, -, *, /, **, %")
    tall2 = float(input("Skirv inn andre tall"))

    if operator == "+":
        print(tall1 + tall2)

    elif operator == "-": 
        print(tall1 - tall2)

    elif operator == "*":
         print(tall1 * tall2)

    elif operator == "/":
        print(tall1 / tall2)

    elif operator == "**":
        print(tall1 ** tall2)

    elif operator == "%":
        print(tall1*tall2/100)

    svar = input("Vil du fortsette? (ja/nei): ").lower()

print("Programmet er avsluttet!")

