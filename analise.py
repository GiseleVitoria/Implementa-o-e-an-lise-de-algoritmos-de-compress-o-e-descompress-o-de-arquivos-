# prompt: amanho do Arquivo	Método	Tamanho Original	Tamanho Comprimido	Taxa de Compressão (%)	Tempo de Execução (s) mostre em forma de tablea
def calcular_taxa_compressao(tamanho_original, tamanho_comprimido):
  """Calcula a taxa de compressão.

  Args:
    tamanho_original: Tamanho do arquivo original em bytes.
    tamanho_comprimido: Tamanho do arquivo comprimido em bytes.

  Returns:
    A taxa de compressão.
  """
  return (tamanho_original - tamanho_comprimido) / tamanho_original * 100


# Substitua pelos seus dados de tamanho de arquivos
arquivos_teste = [
    {"nome": "10mb.txt", "tamanho_original_caracter": 10.241 , "tamanho_comprimido_caracter": 5.154,
     "tamanho_comprimido_palavra": 1.281, "tempo_execucao_caracter": 5.9065, "tempo_execucao_palavra": 4.8077},
    {"nome": "50mb.txt", "tamanho_original_caracter": 50.475, "tamanho_comprimido_caracter": 24.481,
     "tamanho_comprimido_palavra": 5.553, "tempo_execucao_caracter": 29.0481, "tempo_execucao_palavra": 22.2067},
    {"nome": "200mb.txt", "tamanho_original_caracter": 204.801, "tamanho_comprimido_caracter": 103.057,
     "tamanho_comprimido_palavra": 25.601,  "tempo_execucao_caracter": 31.4646, "tempo_execucao_palavra": 109.5476}
]

# Criando o relatório
print("\n>> Relatório de Taxa de Compressão\n\nPara os arquivos 10mb.txt, 50mb.txt e 200mb.txt\n")
print("----------------------------")
print("{:<20} {:<10} {:<25} {:<25} {:<25} {:<25} ".format("Nome do Arquivo", "Método", "Tamanho Original KB", "Tamanho Comprimido KB", "Taxa de Compressão (%)", "Tempo de Execução (s)"))
print("-------------------------------------------------------------------------------------------------------------------------------------")

for arquivo in arquivos_teste:
  taxa_compressao_caracter = calcular_taxa_compressao(arquivo["tamanho_original_caracter"],
                                                   arquivo["tamanho_comprimido_caracter"])
  taxa_compressao_palavra = calcular_taxa_compressao(arquivo["tamanho_original_caracter"],
                                                  arquivo["tamanho_comprimido_palavra"])

  print("{:<20} {:<10} {:<25} {:<25} {:<25.4f} {:<25.4f}".format(arquivo['nome'], "Caracter", arquivo["tamanho_original_caracter"], arquivo["tamanho_comprimido_caracter"], taxa_compressao_caracter, arquivo["tempo_execucao_caracter"]))
  print("{:<20} {:<10} {:<25} {:<25} {:<25.4f} {:<25.4f}".format(arquivo['nome'], "Palavra", arquivo["tamanho_original_caracter"], arquivo["tamanho_comprimido_palavra"], taxa_compressao_palavra, arquivo["tempo_execucao_palavra"]))
  print("-------------------------------------------------------------------------------------------------------------------------------------")