import os
import shutil

pasta = " "

tipos = {
    "Imagens": [".jpg", ".jpeg", ".png", ".gif"],
    "Documentos": [".pdf", ".docx", ".txt"],
    "Planilhas": [".xlsx", ".csv"],
    "apresentacoes": [".pptx"]
}

for arquivo in os.listdir(pasta):
    caminho_arquivo = os.path.join(pasta, arquivo)
    if os.path.isfile(caminho_arquivo):
        for pasta_destino, extensoes in tipos.items():
            if any(arquivo.endswith(ext) for ext in extensoes):
                nova_pasta = os.path.join(pasta, pasta_destino)
                os.makedirs(nova_pasta, exist_ok=True)
                shutil.move(caminho_arquivo, os.path.join(nova_pasta, arquivo))
                break

print("Organização concluída!")   