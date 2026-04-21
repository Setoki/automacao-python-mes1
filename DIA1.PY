# Exercício 1
produtos = ["Notebooks", "Celular", "Tablet", "Computadores", "Câmera"]
for indice, produto in enumerate(produtos):
    print(f'índice {indice}: {produto}')

 # Exercício 2
produto = {"nome": "Notebook", "valor": 2500, "quantidade": 10}
print(f"Produto: {produto['nome']}, | Preço: {produto['valor']}, | Quantidade: {produto['quantidade']}")

# Exercício 3
def calcular_total(valor, quantidade):
    return valor * quantidade

print(f"Total: {calcular_total(produto['valor'], produto['quantidade'])}")