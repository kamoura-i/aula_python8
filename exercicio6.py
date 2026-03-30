salario_tdor = float(input("Digite seu salário: "))
prestaco_serv = float(input("Digite o valor da prestação: "))

if prestaco_serv > (salario_tdor * 0.2):
    print("Empréstimo não permitido")
else:
    print("Empréstimo concedido")