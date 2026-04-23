import openpyxl

# Criando uma planilha do zero
wb = openpyxl.Workbook()
ws = wb.active

# Adicionando cabeçalho
ws.append(["Produto", "Preço", "Quantidade"])

# Adicionando dados
ws.append(["Notebook", 2500, 10])
ws.append(["Celular", 1200, 25])
ws.append(["Tablet", 800, 15])
ws.append(["Monitor", 1500, 8])

# Salvando o arquivo
wb.save("produtos.xlsx")
print("Planilha criada com sucesso!")
# Lendo a planilha
wb2 = openpyxl.load_workbook("produtos.xlsx")
ws2 = wb2.active

for linha in ws2.iter_rows(values_only=True):
    print(linha)