import boto3
import os
import config

s3 = boto3.client('s3')

# Carpeta de destino nueva guardada en config.py
os.makedirs(config.RUTA_DESCARGA, exist_ok=True)#crear dir si no existe

respuesta = s3.list_objects_v2(Bucket=config.BUCKET_NAME)#

print(f"Descargando archivos desde bucket '{config.BUCKET_NAME}'")

for obj in respuesta['Contents']:

    archivo=obj['Key']
    ruta_local_destino = os.path.join(config.RUTA_DESCARGA, f"descargado_{archivo}")
    
    s3.download_file(config.BUCKET_NAME, archivo, ruta_local_destino)
    print(f"🔹 {archivo} → {ruta_local_destino}")