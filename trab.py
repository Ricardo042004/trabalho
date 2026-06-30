import matplotlib.pyplot as plt

arquivo = "Cuiabá,650912\nVárzea Grande,300078\nRondonópolis,244897\nSinop,216067\nCaceres,89478"

with open("municipios_mt.txt", "w") as f:
    f.write(arquivo)

arquivo = "municipios_mt.txt"
municipios = []

with open(arquivo, "r") as f:
  for linha in f:
    nome, populacao = linha.strip().split(",")
    municipios.append((nome, int(populacao)))
    print(f"Município: {nome}, População: {populacao}")

total_habitantes= sum(populacao for _, populacao in municipios)
qtd_municipios = len(municipios)
media = total_habitantes / qtd_municipios

print("=" * 40)
print("RELATÓRIO DOS MUNICÍPIOS DE MT")
print(f"Total de habitantes: {total_habitantes}")
print(f"Quantidade de municípios: {qtd_municipios}")
print(f"Média de habitantes por município: {media:.0f}")

#intervalo básico
minimo = int(input("Digite o valor mínimo: "))
maximo = int(input("Digite o valor máximo: "))

print("\nMunicípios dentro do intervalo:")
encontrou = False

for nome, pop in municipios:
    if minimo <= pop <= maximo:
        print(f"{nome}: {pop} habitantes")
        encontrou = True

if not encontrou:
    print(f"Nenhum município cadastrado possui população entre {minimo} e {maximo} habitantes.")

nomes = [nome for nome, pop in municipios]
populacoes = [pop for _, pop in municipios]

plt.figure(figsize=(10, 5))
plt.bar(nomes, populacoes)
plt.title("População dos Municípios de Mato Grosso")
plt.xlabel("Municípios")
plt.ylabel("População")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("grafico.png")
print("Gráfico salvo como grafico.png")

