# Codigo feito por Morôni Augusto Ribeiro Barra Sol, aluno na FIAP.
# Codigo feito por Morôni Augusto Ribeiro Barra Sol, aluno na FIAP.
# Codigo feito por Morôni Augusto Ribeiro Barra Sol, aluno na FIAP.
# Codigo feito por Morôni Augusto Ribeiro Barra Sol, aluno na FIAP.

# 1 – A Bidu é uma startup na área de Fintech fundada em 2011 que ajuda os usuários a controlar suas fontes de receitas, gastos, dívidas e investimentos.  Ela precisa realizar uma votação para escolher qual dia da semana é o melhor para a realização das lives com o time da mentoria  financeira. Desenvolva um programa em que os colaborantes informem  um dos 5 dias da semana (segunda-feira, terça-feira, quarta-feira, quinta-feira e sexta-feira) da sua preferência para participar da live. Verifique e exiba ao final, qual dia foi o escolhido pelos colaborantes.

# Observação: Verifique o número de colaborantes que irão participar da votação para programar sua estrutura de repetição.

# Ponto de atenção: É importante o programa validar a possibilidade de empate.

# Eu fiz algumas mudanças puramente estética, só pra deixar como eu gosto.
import os #Isso é opcional não influencia em nada ao código
os.system('color 2') # Quando uso o CMD, gosto as letras verdes assim
os.system('cls') # Isso aqui tem mais sentido quando você usar o debbuger no VScode, para limpar o comando da tela... Eu gosto...

print("Participe da votação!")

# Pegar  quantidade de colaborantes:
coworkes = int(input('Informe o número de colaborantes: '))
i = 1
segunda = 0
terca = 0
quarta = 0
quinta = 0
sexta = 0

while (i <= coworkes):
    dias = input('\nQual dia você prefere que a Live aconteça? ').lower()
    match dias:
        case 'segunda-feira':
            segunda += 1
            i += 1
        case 'terça-feira':
            terca += 1
            i += 1
        case 'quarta-feira':
            quarta += 1
            i += 1           
        case 'quinta-feira':
            quinta += 1
            i += 1
        case 'sexta-feira':
            sexta += 1
            i += 1
  
if (segunda > terca and segunda > quarta and segunda > quinta and segunda > sexta):
    dias = 'Segunda-Feira'
elif (terca > segunda and terca > quarta and terca > quinta and terca > sexta):
    dias = 'Terça-Feira'
elif (quarta > segunda and quarta > terca and  quarta > quinta and quarta > sexta):
    dias = 'Quarta-Feira'
elif (quinta > segunda and quinta > terca and quinta > quarta and  quinta > sexta):
    dias = 'Quinta-Feira'
elif (sexta > segunda and sexta > terca and sexta > quarta and sexta > quinta):
    dias = 'Sexta-Feira'
else:
    dias = 'EMPATE!!'

if (dias == 'EMPATE!!'):
    print(f'\nNão foi possível escolher um dia devido ao {dias}')
else:
    print(f'\nO dia escolhido pelos colaborantes é: {dias}')
    
input('Precione ENTER para fechar..\n')
    