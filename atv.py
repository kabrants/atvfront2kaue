lista = []
quantidade_m = 0
quantidade_f = 0
soma_altura_m = 0


for i in range(2):
    nome = input(f"Digite o nome da {i + 1}. pessoa: ")
    altura = float(input("Digite a altura: "))
    genero = input("Digite o gênero: (M/F): ").upper()

    registro = {"nome": nome, "altura": altura, "genero": genero}
    lista.append(registro)

maior_altura = lista[0]["altura"]
menor_altura = lista[0]["altura"]


for registro in lista:
    if registro["altura"] > maior_altura:
        maior_altura = registro["altura"]

    if registro["altura"] < menor_altura:
        menor_altura = registro["altura"]

    if registro["genero"] == "M":
        soma_altura_m  += registro["altura"]
        quantidade_m += 1

    elif registro["genero"] == "F":
        quantidade_f += 1

if quantidade_m > 0:
    media_altura_m = soma_altura_m / quantidade_m
else:
    media_altura_m = 0

print("\n--- RESULTADOS ---")
print("Maior altura:", maior_altura)
print("Menor altura:", menor_altura)
print("Média de altura dos homens:", media_altura_m)
print("Quantidade de mulheres:", quantidade_f)

        

