listapar = []
listaimpar = []
num = 0
while num < 11:
    num = int(input('Digite um número: '))
    if num % 2 == 0:
        listapar.append(num)
        num+=1
    else:
        listaimpar.append(num)
        num+=1

print(f'A lista de números impares: {listaimpar}')
print(f'A lista de números pares: {listapar}')