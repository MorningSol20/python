# Codigo feito por Morôni Augusto Ribeiro Barra Sol, aluno na FIAP.
# Codigo feito por Morôni Augusto Ribeiro Barra Sol, aluno na FIAP.
# Codigo feito por Morôni Augusto Ribeiro Barra Sol, aluno na FIAP.
# Codigo feito por Morôni Augusto Ribeiro Barra Sol, aluno na FIAP.

# 2 – A compra de um veículo pode ser realizada parcelada. Crie um programa que receba o valor de um carro e mostre uma tabela com os seguintes dados: preço final, quantidade de parcelas e valor da parcela. Considere o seguinte:

# a) O preço final para compra à vista tem um desconto de 20%.

# b) A quantidade de parcelas pode ser 6, 12, 18, 24, 30, 36, 42, 48, 54 e 60.
# Eu fiz algumas mudanças puramente estética, só pra deixar como eu gosto.
import os #Isso é opcional não influencia em nada ao código
os.system('color 2') # Quando uso o CMD, gosto as letras verdes assim
os.system('cls') # Isso aqui tem mais sentido quando você usar o debbuger no VScode, para limpar o comando da tela... Eu gosto...

price = int(input('Digite o preço do carro: '))

print(f'\nPreço final á vista com desconto de 20%: R$ {(price * 0.8):.2f}')

parcelas = 20600.00

for i in range(6,61,6):
    print(f'\nPreço final parcelado em {i}x são R$ {(parcelas):.2f} com parcelas de R$ {(parcelas/i):.2f}')
    parcelas += 600

input('\nPressione ENTER pra fechar...\n')