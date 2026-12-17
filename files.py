import os
import shutil
import sys
import json
import logging

from pathlib import Path
from datetime import datetime


def organizar(caminho):
     categorias = [
        "Área de Trabalho",
        "Documentos",
        "Documents",
        "Downloads",
        "Imagens",
        "Images",
        "Modelos",
        "Models",
        "Músicas",
        "Music",
        "Projetos",
        "Projects",
        "Público",
        "Public",
        "Vídeos",
        "Videos"
    ]



     categorias_arquivos = {
    "Videos": [".mp4", ".mkv", ".avi"],
    "Imagens": [".png", ".jpg", ".jpeg"],
    "Documentos": [".pdf", ".docx", ".txt"]
}
     diretorios = os.listdir(caminho)
     for diretorio in categorias:
          if diretorio in diretorios:
               caminho_completo = os.path.join(caminho, diretorio)
               conteudo = os.listdir(caminho_completo)
               for tipo, extensao in categorias_arquivos.items():
                    if extensao in conteudo:
                         print("teste")
                    elif tipo in conteudo:
                         print("teste")
