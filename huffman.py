import os, glob
import ast
from datetime import datetime
from itertools import chain

# Classe para representar uma fila de símbolos, que pode ser usada na construção da Árvore de Huffman.
class FilaLista:
    #
    # Construtor da classe `FilaLista`.
    # Entrada: `texto` (str) - texto a ser codificado,
    #          `tipo_fila` (str) - tipo de codificação ("caracter" para caractere a caractere ou "palavra" para palavras inteiras, padrão é "caracter").
    # Retorno: Nenhum.
    # Pré-condição: Nenhuma.
    # Pós-condição: Inicializa os atributos da classe.
    #
    def __init__( self, texto, tipo_fila="caracter" ):
        self.texto = texto
        self.nos = []
        self.tipo_fila = tipo_fila

    #
    # Insere um símbolo na lista se ele não existir ou incrementa a frequência se já existir.
    # Entrada: `simbolos` (dict) - dicionário com a contagem de símbolos,
    #          `simbolo` (str) - símbolo a ser inserido ou atualizado.
    # Retorno: `simbolos` (dict) - dicionário atualizado com a nova contagem.
    # Pré-condição: O dicionário deve ser do tipo `dict`.
    # Pós-condição: O símbolo é inserido ou atualizado no dicionário.
    #
   
    def inserirSimbolo( self, simbolos, simbolo ):  # insere símbolo se não existir # incrementa a frequência do símbolo se já existir
        if simbolos.get(simbolo) == None: #is None????
            simbolos[simbolo] = 1
        else:
            simbolos[simbolo] += 1

        return simbolos

     #
    # Cria a lista de símbolos com base no tipo de codificação especificado (`tipo_fila`).
    # Entrada: Nenhuma.
    # Retorno: `nos` (list) - lista de nós com símbolos e suas frequências.
    # Pré-condição: `tipo_fila` deve ser um valor válido ("caracter" ou "palavra").
    # Pós-condição: A lista de nós é criada com base no tipo de codificação.
    #
    def criarLista( self ): # Lista == fila
        if self.tipo_fila == "caracter":
            return self.criarPorCaractere()
        else:
            return self.criarPorPalavra()
    #
    # Cria uma lista de nós a partir do texto, considerando palavras como símbolos.
    # Descrição: Letras e números são tratados como parte de uma palavra; caracteres especiais são considerados palavras separadas.
    # Entrada: Nenhuma.
    # Retorno: `nos` (list) - lista de nós com símbolos e suas frequências.
    # Pré-condição: O atributo `texto` deve estar inicializado.
    # Pós-condição: Retorna nós de símbolos por palavra.
    #
    def criarPorPalavra( self ):

        auxStr = ""
        simbolos = dict()
        
        # para cada caracter no texto
        for caracter in self.texto:
        
            # obtém código ascii do caractere
            cofigoASCII  = ord(caracter)
        
            # se o código ascii não é letra do alfabeto
            if ( cofigoASCII  >= 0 and cofigoASCII  <= 47 ) or ( cofigoASCII  >= 58 and cofigoASCII  <= 64 ) or ( cofigoASCII  >= 91 and cofigoASCII  <= 96 ) or ( cofigoASCII  >= 123 and cofigoASCII  <= 127 ):

               # se a string não está vazia, insere a string como símbolo
                if auxStr != "":
                    simbolos = self.inserirSimbolo( simbolos, auxStr )
                    auxStr = ""

                # insere caractere como símbolo
                simbolos = self.inserirSimbolo( simbolos, caracter )

            # se é letra do alfabeto, concatena como string
            else:
                auxStr = auxStr + caracter

         # se a string restante não está vazia, insere como símbolo
        if auxStr != "":
            simbolos = self.inserirSimbolo( simbolos, auxStr )

        # cria array de nos
        for simbolo in simbolos:
            self.inserirNo( No( simbolos[simbolo], simbolo ) )

        return self.nos

    #
    # Cria uma lista de nós a partir do texto, considerando cada caractere individualmente como um símbolo.
    # Entrada: Nenhuma.
    # Retorno: `nos` (list) - lista de nós com símbolos e suas frequências.
    # Pré-condição: O atributo `texto` deve estar inicializado.
    # Pós-condição: Retorna nós de símbolos por caractere.
    #
    def criarPorCaractere( self ):
        simbolos = dict()

        # para cada caractere no texto, insere o caractere como símbolo
        for simbolo in self.texto:
            simbolos = self.inserirSimbolo( simbolos, simbolo )

        # cria nos
        for simbolo in simbolos:
            self.inserirNo( No( simbolos[simbolo], simbolo ) )

        return self.nos

    #
    # Insere um nó na lista de nós.
    # Entrada: `No` - objeto do tipo `No` a ser inserido.
    # Retorno: Nenhum.
    # Pré-condição: O objeto fornecido deve ser uma instância da classe `No`.
    # Pós-condição: O nó é adicionado à lista de nós.
    #
    def inserirNo( self, No ):
        self.nos.append( No )

     #
    # Imprime a lista de nós, mostrando o símbolo e sua frequência.
    # Entrada: Nenhuma.
    # Retorno: Nenhum.
    # Pré-condição: A lista de nós deve estar inicializada.
    # Pós-condição: Cada nó é impresso no console.
    #
    def imprimirFila( self ):
        for No in self.nos:
            print(No.simbolo, ':', No.frequencia)

    
    # 
    # Extrai o nó com a menor frequência da lista de nós.
    # Entrada: Nenhuma.
    # Retorno: Nó com a menor frequência ou `None` se a lista estiver vazia.
    # Pré-condição: A lista de nós deve estar inicializada.
    # Pós-condição: O nó de menor frequência é removido da lista.
    #
    def extrairMinimo( self ):
        indice = None
        for i, No in enumerate(self.nos):
            if indice == None:
                indice = i
                
            elif No.frequencia < self.nos[indice].frequencia:
                indice = i
    
         # se tem indice
        if indice != None:
            # define indice de resultado para retornar
            resultado = self.nos[indice]

           # remove o no do indice
            del self.nos[indice]
    
            return resultado

        return None

# Classe para representar um Nó de uma Árvore de Huffman
class No:  

    #
    # Inicializa a classe `No`.
    # Entrada: `frequencia` (int) - frequência do símbolo, 
    #          `simbolo` (str) - símbolo representado pelo nó,
    #          `esq` (No) - nó filho esquerdo (padrão é None),
    #          `dir` (No) - nó filho direito (padrão é None),
    #          `code` (str) - código Huffman associado ao nó (padrão é uma string vazia).
    # Retorno: Nenhum.
    # Pré-condição: Nenhuma.
    # Pós-condição: Inicializa os atributos do nó com os valores fornecidos.
    #
    def __init__(self, frequencia, simbolo, esq = None, dir = None, code = ""):  
        # frequencia
        self.frequencia = frequencia  
  
        # simbolo
        self.simbolo = simbolo  
  
        # esq
        self.esq = esq  
  
        # dir
        self.dir = dir  
  
        # [0, 1]  
        self.code = code
    #
    # Verifica se o nó é uma folha (não possui filhos).
    # Entrada: Nenhuma.
    # Retorno: `True` se o nó é uma folha, `False` caso contrário.
    # Pré-condição: Nenhuma.
    # Pós-condição: Retorna verdadeiro se o nó não tiver filhos.
    #
    # retorna verdadeiro se for folha
    def ehFolha( self ):
        if not self.esq and not self.dir:
            return True
        else:
            return False
    #
    # Define o código Huffman para o nó e seus filhos.
    # Entrada: `code` (str) - código parcial a ser concatenado (padrão é uma string vazia).
    # Retorno: Nenhum.
    # Pré-condição: O código fornecido deve ser uma string.
    # Pós-condição: O atributo `code` dos nós folha é atualizado com o código completo.
    #
    def definirCodigo( self, code = "" ):

        #self.code = code + self.code
        code = code + str( self.code )
    
        if self.esq:
            self.esq.definirCodigo( code )

        if self.dir:        
            self.dir.definirCodigo( code )

        if self.ehFolha():
            self.code = code  
        
    #
    # Imprime todos os nós da árvore em ordem.
    # Entrada: Nenhuma.
    # Retorno: Nenhum.
    # Pré-condição: A árvore deve estar construída.
    # Pós-condição: Os símbolos, códigos e frequências são impressos no console.
    #
    def imprimirArvore( self ):

        if self.esq:
            self.esq.imprimirArvore()

        if ( self.simbolo ):
            print( 'simbolo: \"' + str(self.simbolo) + '\" code:', self.code, " frequencia: " + str(self.frequencia) )

        if self.dir:        
            self.dir.imprimirArvore()
    #
    # Gera um dicionário Python com os símbolos e seus códigos Huffman.
    # Entrada: `dicionario_gerado` (dict) - dicionário onde serão armazenados os símbolos e seus códigos.
    # Retorno: Dicionário atualizado com os símbolos e seus códigos.
    # Pré-condição: O dicionário fornecido deve ser do tipo `dict`.
    # Pós-condição: O dicionário contém o código Huffman para cada símbolo.
    #
    def gerarDicionario( self, dicionario_gerado ): # gera dicionário python pelos nos da árvore

        if self.esq:
            self.esq.gerarDicionario( dicionario_gerado )

        if ( self.simbolo ):
            dicionario_gerado[self.simbolo] = self.code

        if self.dir:        
            self.dir.gerarDicionario( dicionario_gerado )
            
        return dicionario_gerado

# Classe para representar a codificação de Huffman.
class Huffman:  

    #
    # Inicializa a classe Huffman.
    # Entrada: lista de símbolos do tipo `FilaLista`, que contém a frequência dos símbolos.
    # Retorno: Nenhum.
    # Pré-condição: Nenhuma.
    # Pós-condição: Inicializa os atributos da classe.
    # 
    def __init__(self, listF: FilaLista = None ):
        self.listF = listF
        self.arvore = None
        self.dicionario_huffman = None

    #
    # Cria a árvore de Huffman a partir da lista de símbolos fornecida.
    # Entrada: Nenhuma.
    # Retorno: A raiz da árvore de Huffman criada.
    # Pré-condição: A lista de símbolos (`listF`) deve estar inicializada.
    # Pós-condição: A árvore de Huffman é criada e o dicionário de codificação é gerado.
    #
    def criarArvore( self ):
        listF = self.listF
        while len(listF.nos) > 1:
            esq = listF.extrairMinimo()
            esq.code = "0"
            dir = listF.extrairMinimo()
            dir.code = "1"
            z = No( esq.frequencia + dir.frequencia, None, esq, dir )
            listF.inserirNo( z ) # insere z na fila

        self.arvore = listF.extrairMinimo()
        self.arvore.definirCodigo()
        self.dicionario_huffman = self.arvore.gerarDicionario( dict() )
        return self.arvore

    #
    # Imprime a estrutura da árvore de Huffman.
    # Entrada: Nenhuma.
    # Retorno: Nenhum.
    # Pré-condição: A árvore de Huffman deve estar criada.
    # Pós-condição: A estrutura da árvore é impressa no console.
    #
    def imprimirArvore( self ):
        self.arvore.imprimirArvore()
    #
    # Converte o texto fornecido em formato binário usando a codificação Huffman.
    # Entrada: `texto` (string a ser codificada).
    # Retorno: Texto convertido em formato binário.
    # Pré-condição: O dicionário de codificação Huffman deve estar criado.
    # Pós-condição: Texto é convertido para binário com base na codificação Huffman.
    #
    def converterTextParaBin( self, texto ):
        if self.listF.tipo_fila == "caracter":
            return self.converterTextPraBinPorCaractere( texto )
        else:
            return self.converterTextParaBinPorPalavra( texto )
    #
    # Converte o texto fornecido em formato binário usando a codificação por caracteres.
    # Entrada: `texto` (string a ser codificada).
    # Retorno: Texto convertido em formato binário por caracteres.
    # Pré-condição: O dicionário de codificação Huffman deve estar criado.
    # Pós-condição: Texto é convertido para binário com base na codificação por caracteres.
    #
    def converterTextPraBinPorCaractere( self, texto ):
        dicionario_huffman = self.dicionario_huffman
        codificado = []  
        for caracter in texto:
            if dicionario_huffman.get(caracter) != None:
                codificado.append( dicionario_huffman[caracter] ) 
            
          # cria string binária
        string = ''.join([str(item) for item in codificado])

        return string 

    #
    # Converte o texto fornecido em formato binário usando a codificação por palavras.
    # Entrada: `texto` (string a ser codificada).
    # Retorno: Texto convertido em formato binário por palavras.
    # Pré-condição: O dicionário de codificação Huffman deve estar criado.
    # Pós-condição: Texto é convertido para binário com base na codificação por palavras.
    #
    def converterTextParaBinPorPalavra( self, texto ):
        dicionario_huffman = self.dicionario_huffman
        codificado = [] 
        auxStr = ""
        for caracter in texto:

           # obtém código ascii do caractere
            cofigoASCII  = ord( caracter )

              # se o código ascii não é letra do alfabeto
            if ( cofigoASCII  >= 0 and cofigoASCII  <= 47 ) or ( cofigoASCII  >= 58 and cofigoASCII  <= 64 ) or ( cofigoASCII  >= 91 and cofigoASCII  <= 96 ) or ( cofigoASCII  >= 123 and cofigoASCII  <= 127 ):
    
                # se a string não estiver vazia e existir no dicionário huffman, insira a string huffman codificada
                if auxStr != "" and dicionario_huffman.get(auxStr) != None:
                    codificado.append( dicionario_huffman[auxStr] )
                    auxStr = "" 

                # inserir caractere huffman codificado
                codificado.append( dicionario_huffman[caracter] )

            # senão se for uma letra do alfabeto, concatenar como string
            else:
                auxStr = auxStr + caracter

        ## se a string restante não estiver vazia e existir em dicionario_huffman, então insira a string huffman codificada
        if auxStr != "" and dicionario_huffman.get(auxStr) != None:
            codificado.append( dicionario_huffman[auxStr] )
            auxStr = ""
    
        # criarLista string binária
        string = ''.join([str(item) for item in codificado])

        return string    
  
    #
    # Converte uma string binária em texto usando o dicionário de Huffman.
    # Entrada: `texto` (string binária a ser decodificada).
    # Retorno: Texto decodificado.
    # Pré-condição: O dicionário de codificação Huffman deve estar criado.
    # Pós-condição: Texto binário é decodificado para o formato original.
    #   
    def converteBinToTextDict( self, texto ):
        hDict = { v: k for k, v in self.dicionario_huffman.items() } 
        resDecodificado = [] # saida decodificada
        string = ""
        for x in texto:
            string += x
            if hDict.get(string) != None: 
                resDecodificado.append( hDict[string] )
                string = ""

        string = ''.join([str(item) for item in resDecodificado])
        return string

# 
# Converter string binária em bytes
# Entrada: .
# Retorno: dados compactados.
# Pré-condição: Nenhuma.
# Pós-condição: Nenhuma.
#
def _para_Bytes(data):
    #print('\n>> Número de elementos:', len(data)) #, '||', len(data) % 8
    
    byte = []
    for i in range(0, len(data), 8):
        bit = data[i:i+8]
        byte.append( chr(int(bit, 2)) )

    dados_compactados = ''.join([item for item in byte])
    dados_compactados = chr(len(data) % 8) + dados_compactados

    return dados_compactados

# # convert binary string to bytes
# def _to_Bytes(data):
#     print('len:', len(data), '||', len(data) % 8)
#     byte = []
#     for i in range(0, len(data), 8):
#         bits = data[i:i+8]
#         byte.append( chr(int(bits, 2)) )

#     packed_data = ''.join([item for item in byte])
#     packed_data = chr(len(data) % 8) + packed_data

#     return packed_data

# 
# Remover prefixo.
# Entrada: nome do arquivo.
# Retorno: novo nome.
# Pré-condição: Nenhuma.
# Pós-condição: Nenhuma.
#
def remover_prefixo(nomearq):
    # Verifica se o nome do arquivo começa com "Codificado_"
    if nomearq.startswith("Codificado_"):
        return nomearq[len("Codificado_"):]  # Remove o prefixo e retorna o novo nome
    return nomearq  


#
# Comprimir um arquivo de textoo
# Lê um arquivo, cria uma fila de símbolos, gera a árvore de Huffman e codifica o textoo em um formato binário. Salva o resultadoado em um novo arquivo.
# Entrada: nome do arquivo e tipo da codificacao (caracter ou palavra).
# Retorno: nome do arquivo codificado que foi criado .
# Pré-condição: arquivo para codificar.
# Pós-condição: arquivo codificado.
#
def CodificarArquivoHuffman( nomeArquivo, tipo_fila ):
    print("\n>> Codificando arquivo ........\n")
    if not os.path.isfile(nomeArquivo):
        print(f"\nErro: arquivo não encontrado: {nomeArquivo}\n")
    else:
        with open( nomeArquivo, 'r', encoding="UTF-8" ) as handle:
            texto = handle.read()
            handle.close()

    listF = FilaLista( texto, tipo_fila )
    listF.criarLista()
    huf = Huffman( listF )
    huf.criarArvore()
    binCodificado = huf.converterTextParaBin( texto )
    byteCodificado = _para_Bytes( binCodificado )
    
    #print( "\nBinario codificado [\n", binCodificado,"\n]\n")
    
    file_split = os.path.splitext(nomeArquivo)
    nomearq = file_split[0]
    extensaoarq = file_split[1]

    extensaoarq = ".bin"

    file_header = str( huf.dicionario_huffman ) + "\n" + chr(2)
    file_content = bytes( file_header, "UTF-8")
    file_content += bytes( byteCodificado, "ISO-8859-1")

    novoNomeArquivo = "Codificado_" + tipo_fila +  "_" + nomearq  + extensaoarq

    #print('\n', extensaoarq, ' \n')
   

    with open( novoNomeArquivo, 'wb' ) as f:
        f.write(  file_content )
        f.close()
    
    print("\n>> Terminou de codificar\n")
    print("\n>> Nome do arquivo codificado: " + novoNomeArquivo + "\n")
    return novoNomeArquivo

# 
# Decodifica arquivo com o algoritimo de huffman
# Entrada: nome do arquivo.
# Retorno: nome do arquivo.
# Pré-condição: Nenhuma.
# Pós-condição: novo arquivo decodificado.
#
def decodificarArqHuffman( nomeArquivo ):
    print("\n>> Decodificando arquivo ........\n")
    # lendo os dados do arquivo
    with open( nomeArquivo, "rb" ) as handle:
        texto = handle.read()
        handle.close()

    b = bytearray()
    offset = 0
    for i in range(0, len(texto)):
        offset += 1
        if ( texto[i] == 2 ):
            break
    
        b.append(texto[i])

    txx = bytes(b)
    txx = txx.decode("UTF-8")
    dicionario_huffman = ast.literal_eval( str(txx) )

    byteCodificado = texto[offset:]

    compr_ultimo_byte, byteCodificado, ultimo_byte = (byteCodificado[0], 
                                                byteCodificado[1:-1], 
                                                byteCodificado[-1])

    # Se é binário perfeito
    if compr_ultimo_byte == 0:
        compr_ultimo_byte = 8

    binCodificado = []

    # anexar todos os bytes, exceto o último
    for byte in byteCodificado:
        binCodificado.append(bin(byte)[2:].zfill(8))

    # anexar último byte
    binCodificado.append(bin(ultimo_byte)[2:].zfill(compr_ultimo_byte))

    # criarLista string binária
    binCodificado = ''.join([item for item in binCodificado])

    huf = Huffman()
    huf.dicionario_huffman = dicionario_huffman

    #print( "\nBinario codificado [\n", binCodificado,"\n ] \n")
    
    file_split = os.path.splitext( nomeArquivo )
    nomearq = file_split[0]
    extensaoarq = file_split[1]
    extensaoarq = ".txt" # sustitui a extensao do arquivo para txt
    nomearq = remover_prefixo(nomearq)
    novoNomeArquivo = "Decodificado_" + nomearq  + extensaoarq
    
    with open( novoNomeArquivo, 'w', encoding="UTF-8" ) as f:
        f.write( huf.converteBinToTextDict( binCodificado ) )
        f.close() 
    
    print("\n>> Terminou de decodificar\n")
    print("\n>> Nome do arquivo decodificado: " + novoNomeArquivo + "\n")

    #abrir_arquivo(novoNomeArquivo)

    return novoNomeArquivo


# 
# Abre o arquivo e mostra seu conteudo
# Entrada: Nome do arquivo.
# Retorno: Nenhum retorno.
# Pré-condição: arquivo exitente.
# Pós-condição: mostra o conteudo do arquivo.
#
def abrir_arquivo(nome_arquivo):
    while True:
        escolha = input("\nDeseja abrir o arquivo? [1] Sim [0] Não\n> ")
        
        if escolha == '1':
            
            try:
                # Tenta abrir o arquivo
                with open(nome_arquivo, 'r', encoding='UTF-8') as arquivo:
                    conteudo = arquivo.read()
                    print("\n>> Conteúdo do arquivo:\n")
                    print(conteudo)
            except FileNotFoundError:
                print(f"\nErro: O arquivo '{nome_arquivo}' não foi encontrado.")
            break  
        elif escolha == '0':
            print("")
            break  # Sai do loop sem abrir o arquivo
        else:
            print("Opção inválida. Por favor, escolha [1] para Sim ou [0] para Não.")

# 
# Tamanho de um texto em um arquivo, .
# Entrada: nome arquivo.
# Retorno: inteiro tamanho do texto .
# Pré-condição: Nenhuma.
# Pós-condição: Nenhuma.
#
def descobrir_tamanho(nomearquivo):
    try:
        with open(nomearquivo, "r", encoding='UTF-8') as arq:
            conteudo = arq.read()
            tam = len(conteudo)
        
        return tam
    except FileNotFoundError:
        print("\nErro ao abrir o arquivo em descobrir_tamanho")
        return 0

# 
# Menu principal.
# Entrada: Nenhuma.
# Retorno: Nenhum retorno.
# Pré-condição: Nenhuma.
# Pós-condição: Nenhuma.
#
# def menuPrincipal():
#     while True:
#         print("\n\n..........      Menu Principal      .......... \n")
#         print("[1] Compactar arquivo    (usando codificação por caracter)")
#         print("[2] Descompactar arquivo (usando codificação por caracter)")
#         print("[3] Compactar arquivo    (usando codificação por palavra)")
#         print("[4] Descompactar arquivo (usando codificação por palavra)")
#         print("[5] Sair")

#         opcao = input("> ")

#         if opcao == '1':
#             # Chama função para compactar por caracter
#             print("\n>> Compactar arquivo (usando codificação por caracter)\n")
#             print( "Digite o diretorio do arquivo: " )
#             nomeArquivo = input()
#             abrir_arquivo(nomeArquivo)
#             CodificarArquivoHuffman( nomeArquivo, "caracter" )
#             print("\n")
#         elif opcao == '2':
#             # Chama função para descompactar por caracter
#             print("\n>> Descompactar arquivo (usando codificação por caracter)")
#             print( "Digite o nome do arquivo: " )
#             nomeArquivo = input()
#             decodificarArqHuffman( nomeArquivo )
#             print("\n")
#         elif opcao == '3':
#             # Chama função para compactar por palavra
#             print("\n>> Compactar arquivo (usando codificação por palavra)")
#             print( "Digite o diretorio do arquivo: " )
#             nomeArquivo = input()
#             abrir_arquivo(nomeArquivo)
#             CodificarArquivoHuffman( nomeArquivo, "palavra" )
#             print("\n")
#         elif opcao == '4':
#             # Chama função para descompactar por palavra
#             print("\n>> Descompactar arquivo (usando codificação por palavra)")
#             print( "Digite o nome do arquivo: " )
#             nomeArquivo = input()
#             decodificarArqHuffman( nomeArquivo )
#             print("\n")
#         elif opcao == '5':
#             print("Encerrando o programa...")
#             break
#         else:
#             print("\nOpção inválida! Tente novamente.\n")

# menuPrincipal()
