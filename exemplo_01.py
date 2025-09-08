# n1 = 10
# n2 = 20

# media = (n1 + n2) / 2

# # print(media)

# # Desconto porcetagem 12%
# preco = 849.90
# desconto = preco * (12/100)
# total = preco - desconto
# print(f'Desconto de {desconto:.2f}')
# print(f'Valor á pagar {total:.2f}')

idade = int(input('Informe a idade: '))
acompanhante = input('Acompanhante? ').upper()

if idade >= 16 or acompanhante == "SIM":
    print('Liberado')
else:
    print('Você não poderá entrar')