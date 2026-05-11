# Listas e funções

lista = [4, 6, 7, 2, 3, 3, 9]
print(lista)

#len(lista) - retorna o tamano de uma lista

tamanho = len(lista)
print(tamanho)
# ou
print(len(lista))

# sum(lista) - retorna o somatório dos itens da lista
print(sum(lista))

# max(lista) - retorna o maior item da lista
print(max(lista))

# min(lista) - retorna o menor item da lista
print(min(lista))

# lista.count(item) - retorna quantas vezes o item aparece na lista
print(f'o número 3 aparece {lista.count(3)} vezes')

# lista.index(indice) - retora o indice onde o item se encontra, retorna a posição
# (apenas a primeira ocorrencia)
print(lista.index(3))

# lista.sort() - ordena a lista em ordem crescente
lista.sort()
print(lista)

nomes = ["Paulo", 'João', "Ana", "Antonio"] #em string, ordena em ordem alfabetica
nomes.sort()
print(nomes)

# lista.sort(reverse=True) - ordena a lista em ordem decrecente
lista.sort(reverse=True)
print(lista)

# lista.clear() - remove todos os itens da lista
lista.clear()
print(lista)

# lista.copy() - retorna uma cópia de uma lista
lista = [2, 6, 7, 8]
lista2 = lista.copy()
lista2.append(100)
print(lista)
print(lista2)

# concatenação de listas (juntar duas ou mais listas)
lista1 = [5, 7, 9]
lista2 = [9, 10, 2, 4]
lista3 = lista1 + lista2 + lista1 + lista2
print(lista3)

# operador in: verifica se um item existe na lista
lista = [4, 7, 8, 2, 3, 3, 78]
numero = int(input("Digite um número: "))
if numero in lista:
    print(f'O número {numero} aparece {lista.count(numero)} vezes.')
else:
    print(f'O número {numero} não está na lista.')