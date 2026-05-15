#cadastro de 10 alunos
# for p in range (10):
#    print(f'Aluno {p + 1}')
#    n1 = float(input('Informe sua nota: '))
#    n2 = float(input('Informe sua nota: '))
#    n3 = float(input('Informe sua nota: '))
#    n4 = float(input('Informe sua nota: '))

#    n = n1 + n2 +n3 + n4
# #    média = n / 4
#    print(f'A média é {média:.2f}')
# # 4 notas para cada um
#calcular a média final de cada aluno a partir das notas informadas 
#final de cada cadastro, exibir a média obtida com duas casas decimais.

#ou:

for p in range(10):
      print(f'Aluno {p +1}')
      soma = 0
      
      for n in range(4):
         n= float(input('Digite sua nota: '))
         print(f'Sua nota é: {n}')

         soma = soma +n # soma += n
      media = soma / 4
      print( f'A soma total é: {soma}')
      print( f' A média é: {media:.2f}')
