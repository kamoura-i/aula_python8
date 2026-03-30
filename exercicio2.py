num1 = int(input("Digite algum numero: "))
num2 = int(input("Digite outro numero: "))

if num1 > num2:
    print(f'O maior número é {num1} e a diferença entre os numeros digitados {num1 - num2}')
else:
    print(f'O maior número é {num2} e a diferença entre os numeros digitados é {num2 - num1}')
