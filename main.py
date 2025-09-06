import os
import shutil
from datetime import datetime, timedelta

def listar_arquivos(diretorio, log_file):
    try:
        with open(log_file, "w") as log:
            for arquivo in os.listdir(diretorio):
                caminho_arquivo = os.path.join(diretorio, arquivo)
                if os.path.isfile(caminho_arquivo):
                    estat = os.stat(caminho_arquivo)
                    tamanho = estat.st_size
                    data_criacao = datetime.fromtimestamp(estat.st_ctime)
                    data_modificacao = datetime.fromtimestamp(estat.st_mtime)
                    print(f"{arquivo} - {tamanho} bytes")
                    log.write(f"Arquivo: {arquivo} - Tamanho: {tamanho} bytes - Criado: {data_criacao} - Modificado: {data_modificacao}\n")
    except Exception as e:
        print(f"Erro ao listar arquivos de {diretorio}")
        print(e)

def main(origem, destino):
    try:
        os.makedirs(origem, exist_ok=True)
        os.makedirs(destino, exist_ok=True)

        log_origem = "backupsFrom.log"
        log_destino = "backupsTo.log"

        limite_data = datetime.now() - timedelta(days=3)

        listar_arquivos(origem, log_origem)

        for arquivo in os.listdir(origem):
            caminho_arquivo = os.path.join(origem, arquivo)
            if os.path.isfile(caminho_arquivo):
                try:
                    data_criacao = datetime.fromtimestamp(os.stat(caminho_arquivo).st_ctime)
                    if data_criacao < limite_data:
                        os.remove(caminho_arquivo)
                    else:
                        shutil.copy2(caminho_arquivo, destino)
                except Exception as e:
                    print(f"Erro ao processar arquivo {arquivo}: {e}")

        listar_arquivos(destino, log_destino)
        print("Backups feitos com sucesso.")
    except Exception as e:
        print("Erro geral.")
        print(e)

if __name__ == "__main__":
    origem = r"C:\home\valcann\backupsFrom"
    destino = r"C:\home\valcann\backupsTo"
    main(origem, destino)
