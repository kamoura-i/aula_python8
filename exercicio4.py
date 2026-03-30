num = int(input("Digite um numero inteiro: "))

if 0 < num < 1000:
    centena = num // 100 #323 -- > 3
    unidade = num % 10 # 323 -- > 3
    dezena = (num % 100) // 10
print(centena + unidade + dezena)
