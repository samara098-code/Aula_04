# MATCH CASE
print(
    '''
    1 - Hamburguer
    2 - Pizza
    3 - Salada
    '''
)

opcao = input("Esxolha um lanche: ")
match opcao:
    case "1":
        print('Hamburguer')
    case "2":
        print('Pizza')
    case "3":
        print('Salada')
    case _:
        print('Opção Inválida!')
        

# Exemplo 02
nota = float(input('Informe a nota do aluno: '))
match nota:
    case 1 | 2 | 3: # n if 1 <= n <= 3:
        print('Desempenho Muito Baixo')
    case 4 | 5| 6: # n if 4 <= n <= 6:
        print('Razoável, mas precisa melhorar')
    case 7:
        print('Bom')
    case n if 8 <= n <= 10:
        print('Exelente')
    case _:
        print('Nota invalida!')
