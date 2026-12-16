
from cryptography.fernet import Fernet
import os


# 1. Gerar uma chave de criptografia e salvar
def gerar_chave():
    chave = Fernet.generate_key()

    with open("chave.key", "wb") as chaves_file:
        chaves_file.write(chave)


# 2. Carregar a chave salva
def carregar_chave():
    with open("chave.key", "rb") as chaves_file:
        return chaves_file.read()


# 3. Simular a criptografia de um único arquivo
def criptografar_arquivo(arquivo, chave):
    f = Fernet(chave)

    with open(arquivo, "rb") as file:
        dados = file.read()

    dados_encriptados = f.encrypt(dados)

    print(f"Arquivo analisado: {arquivo}")
    print(f"Tamanho original: {len(dados)} bytes")
    print(f"Tamanho criptografado: {len(dados_encriptados)} bytes")

    return dados_encriptados


# 4. Encontrar arquivos para a simulação
def encontrar_arquivos(diretorio):
    lista = []

    for raiz, diretorios, arquivos in os.walk(diretorio):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)

            if nome != "ransomware.py" and not nome.endswith(".key"):
                lista.append(caminho)

    return lista


# 5. Mensagem demonstrativa
def criar_mensagem_resgate():
    with open("LEIA ISSO.txt", "w", encoding="utf-8") as f:
        f.write("SIMULACAO EDUCACIONAL\n")
        f.write("Este projeto demonstra o funcionamento da criptografia.\n")
        f.write("Nenhum arquivo original foi modificado.\n")


# 6. Execução principal
def main():
    if os.path.exists("chave.key"):
        chave = carregar_chave()
    else:
        gerar_chave()
        chave = carregar_chave()

    arquivos = encontrar_arquivos("test_files")

    for arquivo in arquivos:
        criptografar_arquivo(arquivo, chave)

    criar_mensagem_resgate()

    print("Simulação concluída!")
    print("Arquivos originais preservados.")


if __name__ == "__main__":
    main()
