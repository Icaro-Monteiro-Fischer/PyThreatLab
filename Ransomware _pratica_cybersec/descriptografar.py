from cryptography.fernet import Fernet
import os

PASTA_PROJETO = os.path.dirname(os.path.abspath(__file__))

# Define a pasta dos arquivos de teste
PASTA_TESTE = os.path.join(PASTA_PROJETO, "test_file")

# Define a localização dos arquivos auxiliares
CAMINHO_CHAVE = os.path.join(PASTA_PROJETO, "chave.key")
CAMINHO_RESGATE = os.path.join(PASTA_PROJETO, "resgate.txt")

def carregar_chave():

    # Carrega a chave armazenada em formato binário
    return open(CAMINHO_CHAVE, "rb").read()

def descriptografar_arquivo(arquivo, chave):
    f = Fernet(chave)

   # Lê o conteúdo do arquivo em formato binário
    with open(arquivo, "rb") as file:
        dados = file.read()
        dados_descriptografados = f.decrypt(dados)

    # Registra o conteúdo recuperado no arquivo
    with open(arquivo, "wb") as file:
        file.write(dados_descriptografados)

def encontrar_arquivos(diretorio):
    lista = []
    for raiz, _, arquivos in os.walk(diretorio):
        for arquivo in arquivos:
            caminho = os.path.join(raiz, arquivo)
            if arquivo.lower().endswith(".txt"):
                lista.append(caminho)
    return lista

def main():
    chave = carregar_chave()
    arquivos = encontrar_arquivos(PASTA_TESTE)
    for arquivo in arquivos:
        descriptografar_arquivo(arquivo, chave)
    print("Arquivos restaurados com sucesso!")

if __name__ == "__main__":
    main()