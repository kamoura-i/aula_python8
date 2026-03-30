numInt = int(input("Digite um numero inteiro com três algarismos: "))

centena = numInt // 100 #323 -- > 3
unidade = numInt % 10 # 323 -- > 3

if centena == unidade:
    print("O número é capicua")
else:
    print("Não é capicua")