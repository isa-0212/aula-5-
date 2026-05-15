print('''
[1] - criança
[2] - adolescente
[3] - adulto   
''')

opção = int(input('Informe a opção: '))

match opção:
    case 1:
        print('criança')
    case 2:
        print('adolescente')
    case 3: 
        print('adulto')
    case _:
        print('Opção inválida') 
    
