import boto3
import os
import config

s3 = boto3.client('s3')

print(f"Subiendo archivos al bucket '{config.BUCKET_NAME}'")

for archivo in os.listdir(config.RUTA_CARGA):#obtiene la lista de archivos desde carpeta

    # Contruye la ruta local: pruebaMultiArchivo/archivoA.txt
    ruta_local = os.path.join(config.RUTA_CARGA, archivo)
    
    # Lo subimos a S3 guardando solo el nombre del archivo
    s3.upload_file(ruta_local, config.BUCKET_NAME, archivo)
    print(f"🔹 '{archivo}' cargado correctamente")