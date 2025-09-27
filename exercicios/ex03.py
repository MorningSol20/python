# Hora de decidir! Os colaboradores da sua equipe foram sorteados para ganharem um console de última geração cada um por conta do bom desempenho que tiveram nos últimos projetosPor uma questão de logística, porém, a empresa pede que todos os 5 membros da equipe recebam o mesmo aparelho.
# Crie um algoritmo onde o usuário possa digitar o voto de cada um dos 5 membros da equipe e ao final exiba qual foi o console escolhido e com quantos votos.
# As opcões são: PLAYSTATION XBOX e NINTENDO.
import os

play = 0
xbox = 0
nin = 0
os.system('cls')
# Primeira vez!!!!!!!!!!!!!!!!!!!!!!!!!
i = 0
while True:
    while i < 5:
        print('1. PLAYSTATION \n2. XBOX \n3. NINTENDO.')
        console = int(input('Vote no console desejado: '))
        if (console >= 4):
            os.system('cls')
            print('ERRO: Console inválido!\n')
            continue
        else:
            os.system('cls')
            match console:
                case 1:
                    play += 1
                case 2:
                    xbox += 1
                case 3:
                    nin += 1
            i += 1
    break

if (play > xbox and play > nin):
    print(f'O console escolhido com {play} votos foi PLAYSTATION')
elif (xbox > play and xbox > nin):
    print(f'O console escolhido com {xbox} votos foi XBOX')
elif (nin > xbox and nin > play):
    print(f'O console escolhido com {nin} votos foi NINTENDO')
else:
    print('Empate!')
        



# if (console > 3):
#     print('Console inexistente!')
# else:
#     # Segunda vez!!!!!!!!!!!!!!!!!!!!!!!!!
#     print('1. PLAYSTATION \n2. XBOX \n3. NINTENDO.')
#     console = int(input('Vote no console desejado: '))
#     match console:
#         case 1:
#             play += 1
#         case 2:
#             xbox += 1
#         case 3:
#             nin += 1
        
# if (console > 3):
#     print('Console inexistente!')
# else:
#     # Terceira vez!!!!!!!!!!!!!!!!!!!!!!!!!
#     print('1. PLAYSTATION \n2. XBOX \n3. NINTENDO.')
#     console = int(input('Vote no console desejado: '))
#     match console:
#         case 1:
#             play += 1
#         case 2:
#             xbox += 1
#         case 3:
#             nin += 1
        
# if (console > 3):
#     print('Console inexistente!')
# else:
#     # Quarta vez!!!!!!!!!!!!!!!!!!!!!!!!!
#     print('1. PLAYSTATION \n2. XBOX \n3. NINTENDO.')
#     console = int(input('Vote no console desejado: '))
#     match console:
#         case 1:
#             play += 1
#         case 2:
#             xbox += 1
#         case 3:
#             nin += 1
        
# if (console > 3):
#     print('Console inexistente!')
# else:
#     # Quinta vez!!!!!!!!!!!!!!!!!!!!!!!!!
#     print('1. PLAYSTATION \n2. XBOX \n3. NINTENDO.')
#     console = int(input('Vote no console desejado: '))
#     match console:
#         case 1:
#             play += 1
#         case 2:
#             xbox += 1
#         case 3:
#             nin += 1
# if (console > 3):
#     print('Console inexistente!')
# else:
#     if (play > xbox and play > nin):
#         print(f'O console escolhido com {play} votos foi PLAYSTATION')
#     elif (xbox > play and xbox > nin):
#         print(f'O console escolhido com {xbox} votos foi XBOX')
#     elif (nin > xbox and nin > play):
#         print(f'O console escolhido com {nin} votos foi NINTENDO')
#     else:
#         print('Empate!')



