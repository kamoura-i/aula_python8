nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

if  0 <= nota1 <= 10 and 0 <= nota2 <=10:
    print("Notas validas")
    media = (nota1 + nota2) / 2
    print(f'A sua média é {media}')
else:
    print("Insira notas validas")