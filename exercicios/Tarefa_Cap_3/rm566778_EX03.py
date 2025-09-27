# Codigo feito por Morôni Augusto Ribeiro Barra Sol, aluno na FIAP.
# Codigo feito por Morôni Augusto Ribeiro Barra Sol, aluno na FIAP.
# Codigo feito por Morôni Augusto Ribeiro Barra Sol, aluno na FIAP.
# Codigo feito por Morôni Augusto Ribeiro Barra Sol, aluno na FIAP.

# 3 – Na oferta de um produto de crédito aos clientes, três informações são muito importantes apresentar ao cliente: valor da dívida, a taxa de juros e o número de parcelas para pagamento do empréstimo contraído junto à Fintech. Faça um programa que receba o valor de uma dívida e mostre uma tabela com os seguintes dados:

 

# - Valor da dívida, valor do juros, quantidade de parcelas e valor da parcela.
# Eu fiz algumas mudanças puramente estética, só pra deixar como eu gosto.
import os #Isso é opcional não influencia em nada ao código
os.system('color 2') # Quando uso o CMD, gosto as letras verdes assim
os.system('cls') # Isso aqui tem mais sentido quando você usar o debbuger no VScode, para limpar o comando da tela... Eu gosto...

print('Se você tem dívida: Saiba a quantidade e o valor de cada parcela!!')
print('Faça o teste agora!!')

print('\nOs juros e a quantidade de parcelas seguem a tabela: \n')

print("Quantidade de Parcelas   |   % de Juros sobre o valor inicial da dívida")
print("--------------------------------------------------------------")
print("           1             |                   0%")
print("           3             |                   10%")
print("           6             |                   15%")
print("           9             |                   20%")
print("           12            |                   25%")

depts = int(input('\nDigíte o valor da dívida: '))

juros = 10

print("\n-------------------------------------------------------------------------------------------")
print(f'Total: R$ {depts:.2f} | Juros: 0,00 | Número de parcelas: 1 | Valor da Parcela: {depts:.2f}')
for parcelas in range(3,13,3):
    print("-------------------------------------------------------------------------------------------")
    new_depts = ((depts * juros)/100)
    print(f'Total: R$ {depts+new_depts:.2f} | Juros: {new_depts:.2f} | Número de parcelas: {parcelas} | Valor da Parcela: {(depts+new_depts)/parcelas:.2f}')
    juros += 5

print("-------------------------------------------------------------------------------------------")

input('\nPressione Enter para fechar...\n')