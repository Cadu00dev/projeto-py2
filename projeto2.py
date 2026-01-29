print("Bem vindo a calculadora de contas!")

total_conta = float(input("Qual foi o total da conta? \n"))
gorjeta = int(input("Qual porcentagem desejam dar de gorgeta 10, 12, 15, 20? \n"))
divisão_conta = int(input("Deseja dividir a conta com quantas pessoas? \n"))

porcentagem_gorjeta = total_conta * (gorjeta / 100)
valor_conta = (porcentagem_gorjeta + total_conta) / divisão_conta

print(f"O total da sua conta ja dividido para {divisão_conta} e somado a porcentagem de gorjeta sera:", round(valor_conta, 2))