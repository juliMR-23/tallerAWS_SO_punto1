# Gestión de archivos en Amazon S3 con Boto3

Scripts en Python usando la librería `boto3` para interactuar con Amazon *Simple Storage Service* (S3), permitiendo manipular archivos de forma individual o masiva.

## Estructura de Archivos

* **config.py**: Centraliza el nombre del bucket de AWS y las rutas de las carpetas locales
* **cargar.py**: Sube un único archivo (`README.md`) al bucket
* **cargarMulti.py**: Sube de forma automática todos los archivos que estén dentro de la carpeta local de pruebas
* **verificarBucket.py**: Lista en la terminal los archivos que están guardados en la nube
* **descargar.py**: Descarga un solo archivo (también `README.md`) desde el bucket de S3 a una carpeta local llamada `newDirReadme`
* **descargarMulti.py**: Descarga todos los archivos del bucket en la carpeta local seleccionada

---

> [!NOTE]
> * Configurar las credenciales de AWS en la terminal de Ubuntu (WSL): `aws configure`
> * Instalar la librería de AWS para Python: `pip install boto3`
> * Los archivos de prueba (.txt) no se suben al repo, solo los scripts
