# Codigo feito por Morôni Augusto Ribeiro Barra Sol, aluno na FIAP.
# Codigo feito por Morôni Augusto Ribeiro Barra Sol, aluno na FIAP.
# Codigo feito por Morôni Augusto Ribeiro Barra Sol, aluno na FIAP.
# Codigo feito por Morôni Augusto Ribeiro Barra Sol, aluno na FIAP.

# Toda vez que um cliente realiza um resgate de uma aplicação financeira, o sistema deve calcular a alíquota de imposto de renda (IR) que deve ser aplicada sobre aquele resgate, levando em consideração o número de dias que o valor permaneceu aplicado, de acordo com a tabela abaixo:

# É o que acontece, por exemplo, com o Certificado de Depósito Bancário (CDB), uma aplicação de renda fixa comumente oferecida pelas Fintechs. Outros investimentos em renda fixa, como LCI e LCA, respectivamente, Letra de Crédito Imobiliário e Letra de Crédito do Agronegócio são isentos de imposto de renda. Escreva um programa que receba o tipo de investimento do qual se deseja realizar um resgate (1 para CDB, 2 para LCI e 3 para LCA), o valor a ser resgatado e o número de dias que esse valor permaneceu investido e, se for o caso, calcule o valor referente ao imposto de renda.

# Atenção! O programa deve consistir se o investimento fornecido é válido, ou seja, 1, 2 ou 3.

# Eu fiz algumas mudanças puramente estética, só pra deixar como eu gosto.
import os #Isso é opcional não influencia em nada ao código
os.system('color 2') # Quando uso o CMD, gosto as letras verdes assim 
os.system('cls') # Isso aqui tem mais sentido quando você usar o debbuger no VScode, para limpar o comando da tela... Eu gosto...

print('Investiu? Descubra agora se precisa declarar e quanto no Imposto de Renda!')

print('\nEscolha o tipo de investimento:\n\n1. CDB\n2. LCI\n3. LCA')

tipo = int(input('\nDigíte o tipo de investimento (1, 2 ou 3): '))

if (tipo == 1):
    valor = int(input('\nDigíte o valor a ser resgatado: '))
    dias = int(input('\nDigíte o número de dias que o valor permaneceu investido: '))
    if (dias <= 180):
        pagar = valor * 22.5 / 100
    elif (dias <= 360):
        pagar = valor * 20 / 100
    elif (dias <= 720):
        pagar = valor * 17.5 / 100
    elif (dias > 720):
        pagar = valor * 15 / 100
    
    print(f'\nValor do imposto de renda a ser pago: R$ {pagar:.2f}')
elif (tipo == 2):
    print('\nLetra de Crédito Imobiliário(LCI) é isento de imposto de renda.')
elif (tipo == 3):
    print('\nLetra de Crédito do Agronegócio(LCA) é isento de imposto de renda.')
else:
    print('\nValor inválido!')

input('\nPressione ENTER pra fechar.\n')


