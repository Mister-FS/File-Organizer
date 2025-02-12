import os
import shutil


tipos_arquivos = {
    'json': 'Documentos',
    'pdf': 'Documentos',
    'doc': 'Documentos',
    'docx': 'Documentos',
    'xlsx': 'Documentos',
    'pptx': 'Documentos',
    'dash': 'Documentos',
    'jpg': 'Imagens',
    'jpeg': 'Imagens',
    'png': 'Imagens',
    'gif': 'Imagens',
    'psd': 'Photoshop',
    'mp3': 'Músicas',
    'wav': 'Músicas',
    'mp4': 'Vídeos',
    'avi': 'Vídeos',
    'mkv': 'Vídeos',
    'py': 'Python',
    'js': 'JavaScript',
    'html': 'HTML',
    'css': 'CSS',
    'cpp': 'C++',
    'csproj': 'C#',
    'zip': 'Compactados',
    'rar': 'Compactados',
    '7zip': 'Compactados',
    'smc': 'Roms',
    'sfc': 'Roms',
    'apk': 'Android Apps',
    'webp': 'Imagens'
}

pasta_origem = "C:/Users/USER/Downloads"
pasta_destino = "C:/Users/USER/Downloads/Organizado"

for diretorio in tipos_arquivos.values():
    diretorio_destino_tipo = os.path.join(pasta_destino, diretorio)
    if not os.path.exists(diretorio_destino_tipo):
        os.makedirs(diretorio_destino_tipo)


for arquivo in os.listdir(pasta_origem):
    caminho_arquivo_origem = os.path.join(pasta_origem, arquivo)
    if os.path.isfile(caminho_arquivo_origem):
        tipo_arquivo = arquivo.split('.')[1].lower()
        if tipo_arquivo in tipos_arquivos:
            diretorio_destino_tipo = os.path.join(pasta_destino, tipos_arquivos[tipo_arquivo])
            caminho_arquivo_destino = os.path.join(diretorio_destino_tipo, arquivo)
            shutil.move(caminho_arquivo_origem, caminho_arquivo_destino)
            