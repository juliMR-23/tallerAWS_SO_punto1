import boto3
import os
import config

s3 = boto3.client('s3')

archivo='README.md' #descargar el readme en una carpeta local nueva
carpeta_readme = "newDirReadme"

os.makedirs(carpeta_readme, exist_ok=True)# crea la carpeta
ruta_local_destino = os.path.join(carpeta_readme, f"descargado_{archivo}")
    
s3.download_file(config.BUCKET_NAME, archivo, ruta_local_destino)

print(f"Archivo {archivo} descargado a → {ruta_local_destino}")