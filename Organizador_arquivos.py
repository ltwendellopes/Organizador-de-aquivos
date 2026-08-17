import os
import shutil

tipos = {
    "Imagens": [".jpg", ".jpeg", ".png", ".gif"],
    "Documentos": [".pdf", ".docx", ".txt"],
    "Planilhas": [".xlsx", ".csv"],
    "Apresentacoes": [".pptx"]
}


def destino_sem_conflito(nova_pasta, arquivo):
    """Evita sobrescrever um arquivo existente: adiciona (1), (2)... ao nome."""
    caminho = os.path.join(nova_pasta, arquivo)
    if not os.path.exists(caminho):
        return caminho
    nome, ext = os.path.splitext(arquivo)
    contador = 1
    while os.path.exists(caminho):
        caminho = os.path.join(nova_pasta, f"{nome} ({contador}){ext}")
        contador += 1
    return caminho


pasta = input("Pasta a organizar [Enter = pasta atual]: ").strip() or "."

for arquivo in os.listdir(pasta):
    caminho_arquivo = os.path.join(pasta, arquivo)
    if os.path.isfile(caminho_arquivo):
        for pasta_destino, extensoes in tipos.items():
            if any(arquivo.endswith(ext) for ext in extensoes):
                nova_pasta = os.path.join(pasta, pasta_destino)
                os.makedirs(nova_pasta, exist_ok=True)
                shutil.move(caminho_arquivo, destino_sem_conflito(nova_pasta, arquivo))
                break

print("Organização concluída!")