# 20 numeros aleatorios
import random
lista = []

for i in range(20):
    numero = random.randint(1, 10)
    lista.append(numero)

# Prints
print('A lista com todos os números: ')
print(lista)
print('-')
print('O somatório dos números:')
print(sum(lista))
print('-')
print('O maior e menor número da lista:')
print(max(lista))
print(min(lista))