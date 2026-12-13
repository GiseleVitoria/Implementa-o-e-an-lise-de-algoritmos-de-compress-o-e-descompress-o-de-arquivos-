# 
# Trabalho 1 PAA
# Gisele Vitória Cassuboski
# 04/ago/2025 
# Algoritimo de Huffman
# 

from huffman import *
from analise import *


import time

# 
# Menu principal.
# Entrada: Nenhuma.
# Retorno: Nenhum retorno.
# Pré-condição: Nenhuma.
# Pós-condição: Nenhuma.
#
def menuPrincipal():
    while True:
        print("\n\n..........      Menu Principal      .......... \n")
        print("[1] Compactar arquivo    (usando codificação por caracter)")
        print("[2] Descompactar arquivo (usando codificação por caracter)")
        print("[3] Compactar arquivo    (usando codificação por palavra)")
        print("[4] Descompactar arquivo (usando codificação por palavra)")
        print("[5] Sair")
       

        opcao = input("> ")

        if opcao == '1':
            # Chama função para compactar por caracter
            print("\n>> Compactar arquivo (usando codificação por caracter)\n\nModelo: Extesoes .txt\n")
            print( "Digite o diretorio do arquivo: " )
            nomeArquivo = input()
            abrir_arquivo(nomeArquivo)
            tamanho = descobrir_tamanho(nomeArquivo)
            print(f"\n>> Tamanho: {tamanho} caracteres\n")
            # Medindo o tempo de execução da função
            inicio = time.time()  # Marca o tempo de início
            CodificarArquivoHuffman( nomeArquivo, "caracter" )
            fim = time.time()  # Marca o tempo de fim
            tempo_execucao =0;
            tempo_execucao = fim - inicio  # Calcula o tempo total de execução
            print(f"\n>> Tempo de execução: {tempo_execucao:.4f} segundos")  # Uso de f-string para formatação
            tempo_execucao = (fim - inicio) * 1000  # Converte para milissegundos
            print(f"\n>> Tempo de execução: {tempo_execucao:.4f} milissegundos")  # Uso de f-string para formatação
            print("\n")
        elif opcao == '2':
            # Chama função para descompactar por caracter
            print("\n>> Descompactar arquivo (usando codificação por caracter)\n\nModelo: Extesoes .bin\n")
            print( "Digite o nome do arquivo: " )
            nomeArquivo = input()
            inicio = time.time()  # Marca o tempo de início
            novoNomeArquivo = decodificarArqHuffman( nomeArquivo )
            fim = time.time()  # Marca o tempo de fim
            tempo_execucao =0;
            tempo_execucao = fim - inicio  # Calcula o tempo total de execução
            print(f"\n>> Tempo de execução: {tempo_execucao:.4f} segundos")  # Uso de f-string para formatação
            tempo_execucao = (fim - inicio) * 1000  # Converte para milissegundos
            print(f"\n>> Tempo de execução: {tempo_execucao:.4f} milissegundos")  # Uso de f-string para formatação
            print("\n")

            abrir_arquivo(novoNomeArquivo)
        elif opcao == '3':
            # Chama função para compactar por palavra
            print("\n>> Compactar arquivo (usando codificação por palavra)\n\nModelo:  .txt\n")
            print( "Digite o diretorio do arquivo: " )
            nomeArquivo = input()
            abrir_arquivo(nomeArquivo)
            tamanho = descobrir_tamanho(nomeArquivo)
            print(f"\n>> Tamanho: {tamanho} caracteres\n")
            inicio = time.time()  # Marca o tempo de início
            CodificarArquivoHuffman( nomeArquivo, "palavra" )
            fim = time.time()  # Marca o tempo de fim
            tempo_execucao =0;
            tempo_execucao = fim - inicio  # Calcula o tempo total de execução
            print(f"\n>> Tempo de execução: {tempo_execucao:.4f} segundos")  # Uso de f-string para formatação
            tempo_execucao = (fim - inicio) * 1000  # Converte para milissegundos
            print(f"\n>> Tempo de execução: {tempo_execucao:.4f} milissegundos")  # Uso de f-string para formatação
            print("\n")
        elif opcao == '4':
            # Chama função para descompactar por palavra
            print("\n>> Descompactar arquivo (usando codificação por palavra)\n\nModelo: Extesoes .bin\n")
            print( "Digite o nome do arquivo: " )
            nomeArquivo = input()
            inicio = time.time()  # Marca o tempo de início
            novoNomeArquivo = decodificarArqHuffman( nomeArquivo )
            fim = time.time()  # Marca o tempo de fim
            tempo_execucao =0;
            tempo_execucao = fim - inicio  # Calcula o tempo total de execução
            print(f"\n>> Tempo de execução: {tempo_execucao:.4f} segundos")  # Uso de f-string para formatação
            tempo_execucao = (fim - inicio) * 1000  # Converte para milissegundos
            print(f"\n>> Tempo de execução: {tempo_execucao:.4f} milissegundos")  # Uso de f-string para formatação
            print("\n")

            abrir_arquivo(novoNomeArquivo)
        elif opcao == '5':
            print("Encerrando o programa...")
            break
        else:
            print("\nOpção inválida! Tente novamente.\n")

menuPrincipal()


