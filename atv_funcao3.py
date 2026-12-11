def soma_imposto(taxa, custo):
    imposto = (taxa / 100) * custo
    custo_total = custo + imposto
    return custo_total

taxa_imposto = float(input("Digite a taxa de imposto (em %): "))
custo_produto = float(input("Digite o custo do produto: "))

print("O custo total com imposto é:", soma_imposto(taxa_imposto, custo_produto))