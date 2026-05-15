print('''
Classificação de idade:
adulto: 18 anos
adolescente: 12 anos a 17 anos
criança: 11 anos ou menos
''')

idade = float(input('Informe a idade: '))

match idade:
    case i if  0 <= i < 12:
        print('criança')
    case i if 12 <= i < 18:
        print('adolescente')
    case i if i >= 18: 
        print('adulto')
    case _:
        print('Opção inválida') 