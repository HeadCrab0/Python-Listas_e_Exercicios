#MEDIA ARITMETICA E SOMATORIA
lista = []

for i in range(10):
    num = int(input("Digite um número: "))
    lista.append(num)

lista2 = lista.copy()

# Somatoria
print(f'A somatoria dos números é: {sum(lista)}')

# Media aritmetica
print(f'A média aritmetica dos números é: {(sum(lista2)) // (len(lista2))}')
