import boto3
import config

s3 = boto3.client('s3')

# listar archivos que hay en el bucket
respuesta = s3.list_objects_v2(Bucket=config.BUCKET_NAME)

if 'Contents' in respuesta:
    print(f"Archivos detectados en el bucket '{config.BUCKET_NAME}'")
    for obj in respuesta['Contents']:
        print(f"🔹 {obj['Key']}") # título de cada uno
else:
    print("El bucket está vacío.")