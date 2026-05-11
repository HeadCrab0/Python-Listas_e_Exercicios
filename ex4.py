# Criando as listas vazias
nomes = []
idades = []

# Coletando os dados das 10 pessoas
for i in range(10):
    nome = input('Informe o nome: ')
    nomes.append(nome)
    idade = int(input("DIgite a idade: "))
    idades.append(idade)

print(nomes)
print(idades)

for indice in range(len(nomes)):
    if idades[indice] >= 18:
        print(f'{nomes[indice]} - {idades[indice]}')