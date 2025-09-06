# 📂 Automação de Backups

Este projeto é um script em Python para automatizar a gestão de arquivos de backup.
Ele lista, remove e copia arquivos de acordo com a data de criação, além de gerar logs para acompanhamento.

## ⚙️ Funcionalidades

-   Lista todos os arquivos em um diretório de origem `backupsFrom` com:

    -   Nome
    -   Tamanho
    -   Data de criação
    -   Data da última modificação

-   Salva as informações em um arquivo de log `backupsFrom.log`
-   Remove todos os arquivos com mais de _3 dias_ de criação
-   Copia todos os arquivos com até 3 dias de criação para o diretório de destino `backupsTo`
-   Gera também um log dos arquivos copiados `backupsTo.log`
-   Inclui tratamento de erros para garantir maior confiabilidade

## 📌 Estrutura de Diretórios

Por padrão, os diretórios utilizados são:

```
C:\home\valcann\backupsFrom   -> Origem dos arquivos
C:\home\valcann\backupsTo     -> Destino dos Backups
```

Os logs são salvos no mesmo diretório onde o script é executado:

```
backupsFrom.log
backupsTo.log
```

## 🚀 Como usar

Aqui vão 5 simples passos para usar essa automação:

### 1. Clone ou baixe este repositório

```bash
git clone https://github.com/thadeu-alves/backups-auto
```

### 2. Verifique se possui o Python instalado

```bash
python --version
```

### 3. Ajuste os diretórios no script

```python
if __name__ == "__main__":
    origem = r"C:\home\valcann\backupsFrom" #Origem dos arquivos
    destino = r"C:\home\valcann\backupsTo" #Destino dos Backups
    main(origem, destino)
```

### 4. Execute o script

```bash
python main.py
```

### 5. Verifique os resultados

-   Arquivos antigos (mais de 3 dias) serão removidos.
-   Arquivos recentes serão copiados para o destino.
-   Os relatórios estarão em:
    -   `backupsFrom.log`
    -   `backupsTo.log`
