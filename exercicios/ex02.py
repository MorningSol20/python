#2 - Viajar é bom demais! Uma agência de viagens está propondo uma estratégia para alavancar as vendas após os impactos da pandemia do coronavírus.

#A empresa ofertará descontos progressivos na compra de pacotes dependendo do número de viajantes que estão no mesmo grupo e moram na mesma residência.

#Para ajudar a tornar esse projeto real, você deve criar um algoritmo que receba o VALOR BRUTO do pacote, a CATEGORIA DOS ASSENTOS no vôo e a QUANTIDADE DE VIAJANTES que moram em uma mesma casa e calcule os descontos de acordo com a tabela abaixo:

#    Categoria     |     DESCONTOS
# Econômica        |  2 viajantes 3%
#                  |  3 viaiantes 4%
#                  |  4 viajantes ou mais 5%
# ---------------------------------------------
# Executiva        |  2 viajantes 5%
#                  |  3 viajantes 7%
#                  |  4 viajantes ou mais 8%
# ---------------------------------------------
# Primeira classe  |  2 viajantes 10%
#                  |  3 viajantes 15%
#                  |  4 viajantes ou mais 20%
# ---------------------------------------------

# O programa devera exibir o valor BRUTO DA VIAGEM (o mesmo que foi digitado), o VALOR DO DESCONTO, o VALOR LÍQUIDO DA VIAGEM (valor bruto menos os descontos) e o VALOR MÉDIO por viajante.
import os
os.system('cls') # Para sistemas Windows
# os.system('clear') # Para sistemas linux ou MacOS

# Pegando informações do usuário

print('Bem-vindo a agência de viagens! Veja os descontos disponíveis no momento: \n(Para escolher pressione 1, 2 ou 3)')
# CATEGORIA DOS ASSENTOS
print('1. Economica \n2. Executiva \n3. Primeira classe')
categoria = int(input('Qual a sua CATEGORIA para receber o desconto? '))

# VALOR BRUTO
vb = float(input('Qual valor total da viagem? '))

# QUANTIDADE DE VIAJANTES
viajantes = int(input('Número total de pessoas que viajarão? '))


match categoria:
    # Para Viajantes de classe ECONOMICA
    case 1:
        # calcular porcentagem de 2 viajantes
        if (viajantes == 2):
            vl = vb - (vb*0.03)
        
        # calcular porcentagem de 3 viajantes
        elif (viajantes == 3):
            vl = vb - (vb*0.04)
        
        # calcular porcentagem de 4 ou mais viajantes
        elif (viajantes >= 4):
            vl = vb - (vb*0.05)
    
    # Para Viajantes de classe EXECUTIVA
    case 2:
        # calcular porcentagem de 2 viajantes
        if (viajantes == 2):
            vl = vb - (vb*0.05)
        
        # calcular porcentagem de 3 viajantes
        elif (viajantes == 3):
            vl = vb - (vb*0.07)
        
        # calcular porcentagem de 4 ou mais viajantes
        elif (viajantes >= 4):
            vl = vb - (vb*0.08)

    # Para Viajantes de PRIMEIRA-CLASSE
    case 3:
        if (viajantes == 3):
            # calcular porcentagem de 2 viajantes
            vl = vb - (vb*0.1)
        elif (viajantes == 3):
            # calcular porcentagem de 3 viajantes
            vl = vb - (vb*0.15)
        elif (viajantes >= 4):
            # calcular porcentagem de 4 ou mais viajantes
            vl = vb - (vb*0.2)

if (categoria >= 4):
    print('CATEGORIA DOS ASSENTOS inválida!!')
else:
    print(f'Valor Bruto: R$ {vb:.2f} reais.')
    print(f'Valor do Desconto: R$ {(vl - vb):.2f} reais.')
    print(f'Valor Líquido: R$ {vl:.2f} reais.')
    print(f'Valor Médio por Viajante: R$ {(vl / viajantes):.2f} reais por {viajantes} viajante.')
