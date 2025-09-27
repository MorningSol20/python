# #Verificar se os batimentos cardíacos por minuto se encontram na faixa adequada. Para isso, você deve solicitar que o usuário informe o seu número de BATIMENTOS POR MINUTO (BPM) e a IDADE. A partir disso o script deva verificar e exibir uma mensagem informando se os batimentos do usuário encontram-se DENTRO da faixa adequada, ACIMA da faixa adequada ou ABAIXO da faixa 2 adequada, de acordo com o site Tua Saude (https://www tuasaude.com/frequencia-cardiaca/#:~:text=At%C3%A9%202%20anos%20de%20idade,idosos%3A%2050%20a%2060%20bpm.):

# IDADE BPM
# Até 2 anos 120 a 140 = normal/else anormal
# De 8 anos até 17 anos 80 a 100 = normal/else anormal
# Adulto sedentário 70 a 80 = normal/else anormal
# Idosos 50 a 60 = normal/else anormal


# Pedir idade do usuario
print('Verificador de Frequências cardiacos'.upper())

idade = int(input('Digite sua idade: '))
bpm = int(input('Digite o valor dos batimentos cardiacos (BPM): '))


# Verificando informações
# bebes
if (idade <= 2): 
    if (bpm >= 120 and bpm <= 140): 
        print('O seu batimento cardiaco de', bpm, '(BPM) esta', 'normal'.upper())
    else:
        print('O seu batimento cardiaco de', bpm, '(BPM) esta','anormal'.upper())   

# crianças e adolecentes 
elif (idade >= 8 and idade <= 17): 
    if (bpm >= 80 and bpm <= 100): 
        print('O seu batimento cardiaco de', bpm, '(BPM) esta', 'normal'.upper())
    else:
        print('O seu batimento cardiaco de', bpm, '(BPM) esta','anormal'.upper())   
  

# Adulto sedentário
elif (idade >= 18 and idade < 60): 
    if (bpm >= 70 and bpm <= 80): 
        print('O seu batimento cardiaco de', bpm, '(BPM) esta', 'normal'.upper())
    else:
        print('O seu batimento cardiaco de', bpm, '(BPM) esta', 'anormal'.upper()) 

# Idosos 
elif (idade >= 60): 
    if (bpm >= 50 and bpm <= 60): 
        print('O seu batimento cardiaco de', bpm, '(BPM) esta', 'normal'.upper())
    else:
        print('O seu batimento cardiaco de', bpm, '(BPM) esta', 'anormal'.upper())  


else: 
    print('Valor não inválido!')
