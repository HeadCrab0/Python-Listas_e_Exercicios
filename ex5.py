import random
lista= []

for i in range(10):
    numero = random.randint(0, 100)
    lista.append(numero)

num = int(input("Digite o número que você deseja checar na lista: "))

print(f'o número {num} aparece {lista.count(num)} vezes')