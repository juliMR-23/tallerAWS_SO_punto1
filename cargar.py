import boto3
import config

s3 = boto3.client('s3')
archivo = 'README.md' #usamos el readme de proyecto para probar carga individual

s3.upload_file(archivo, config.BUCKET_NAME, archivo)
print(f"Archivo '{archivo}' subido a bucket '{config.BUCKET_NAME}'")