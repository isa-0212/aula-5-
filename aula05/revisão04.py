valor = float(input('Informe seu valor: '))

print ('''
Formas de pagamento: 
1 - pix (12% de desconto)
2 -  débito (8% de desconto)
3 - crédito (5% de desconto)
4 - dinheiro (15% de desconto)
''')

opção = int(input('\nInforme a opção: '))

desconto = 0

match opção:
    case 1:
        print (' -------Pagamento em Pix-------')
        desconto = valor * 0.12
    case 2:
        print (' -------Pagamento em Débito-------')
        desconto = valor * 0.08
    case 3:
        print (' -------Pagamento em Crédito-------')
        desconto = valor * 0.05
    case 4:
        print (' -------Pagamento em Dinheiro-------')
        desconto = valor * 0.15
    case _:
        operação = False
        print('Opção Inválida')

 

if desconto != 0:
#if operação == True
#if operação in [1,2,3,4]
    valor_final = valor - desconto
    print(f'Preço normal: R${valor:.2f}')
    print(f'Valor de desconto: R${desconto:.2f}')
    print(f'Total à pagar: R${valor_final:.2f}')

else: 
    print('Escolha uma opção válida')