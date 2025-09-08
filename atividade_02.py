valor = int(input("Informe o valor da compra:"))
pagamento = input("A forma de pagamento é á vista ou parcelado? ").upper()

if valor >= 250 and pagamento ==  "Á VISTA":
    desconto = valor * (16/100)
    total = valor - desconto
    print(f'Desconto de {desconto:.2f}')
    print(f'Valor á pagar {total:.2f}')

else:
    print(f'Total sem dsconto {valor:.2f}')