nota1 = float(input("Digite a sua nota: "))
nota2 = float(input("Digite a sua nota: "))
nota3 = float(input("Digite a sua nota: "))

media_pond = (nota1 + nota2 + nota3 * 2) / 3

if media_pond >= 6:
    print("Aprovado")
else:
    print("Reprovado")