ano=int(input("digite o ano de nascimento: "))
ano2=int(input("digite o ano atual: "))
idade= ano2-ano
print('Sua idade é:',idade)
if idade>=16 and idade <=17 :
    print('voto opcional')
elif idade>=0 and idade <=15 :
    print('não pode votar')
else :
    print ('voto obrigatório')