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
     
     
     diretorios = os.listdir(caminho)   #lista os diretorios do caminho passado
     for diretorio in categorias:
          if diretorio in diretorios:
               caminho_completo = os.path.join(caminho, diretorio) 
               #mostra o caminho completo dos diretorios achados e os lista
               conteudo = os.listdir(caminho_completo)
               for arquivo in conteudo:
                    extensao_arquivo = os.path.splitext(arquivo)[1] #acha as extensoes dos arquivos
                    

                    for tipo, extensao in categorias_arquivos.items():
                         if extensao_arquivo in extensao:
                              print(f"arquivos encontrados{arquivo}")
                              print(f"Categoria identificada: {tipo}")
                              print("-" * 30)
                              
                             
                         
                            