# ImpulsaData - Práctica MongoDB

Aplicación de consola en Python que trabaja con MongoDB Atlas sobre la base de datos de **ImpulsaData**, una plataforma que ayuda a personas desempleadas a encontrar ofertas de empleo y cursos de formación según sus competencias.

Al ejecutarla, muestra un menú con 20 operaciones (insertar, actualizar, filtrar, ordenar, eliminar...). Cada operación muestra por pantalla los datos creados, actualizados, obtenidos o eliminados.

## Requisitos

- Python 3
- Una base de datos en MongoDB Atlas (cluster gratuito)

## Instalación

1. Crea y activa un entorno virtual:

```
python -m venv mongoDB-env
.\mongoDB-env\Scripts\Activate.ps1
```

2. Instala las librerías:

```
pip install -r requirements.txt
```

3. Copia el archivo `.env.example`, llámalo `.env` y pon tu string de conexión de Atlas:

```
MONGO_URI=mongodb+srv://USUARIO:CONTRASEÑA@cluster0.xxxxx.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0
```

> El archivo `.env` no se sube a Git porque contiene la contraseña.

## Uso

```
python app.py
```

1. Elige la opción `0` la primera vez para cargar los datos de ejemplo.
2. Elige después cualquier opción del `1` al `20`.
3. Escribe `S` para salir.

## Operaciones

| Nº | Operación |
|----|-----------|
| 1 | Insertar un registro |
| 2 | Insertar varios registros |
| 3 | Actualizar un registro |
| 4 | Actualizar varios registros |
| 5 | Filtrar por un atributo |
| 6 | Filtrar por varios atributos |
| 7 | Registros sin valor nulo en un atributo |
| 8 | Registros que no tienen un atributo |
| 9 | Registros cuyo valor está en una lista |
| 10 | Atributo numérico mayor que un valor |
| 11 | Una condición u otra (OR) |
| 12 | Registros que no cumplen una condición (NOT) |
| 13 | Eliminar un registro |
| 14 | Eliminar varios registros |
| 15 | Búsqueda ordenada ascendente |
| 16 | Búsqueda ordenada descendente |
| 17 | Búsqueda limitada a 10 registros |
| 18 | Filtro con expresión regular |
| 19 | Filtro con operador de array |
| 20 | Filtro de tipo Evaluation (`$expr`) |


## Colecciones

`municipios`, `competencias`, `empresas`, `usuarios`, `ofertas_empleo`, `cursos` y `candidaturas`.

Las competencias de usuarios, ofertas y cursos se guardan como una lista dentro de cada documento.

## Archivos

- `app.py`: la aplicación
- `requirements.txt`: librerías necesarias (`pymongo` y `python-dotenv`)
- `.env.example`: ejemplo de configuración
- `.gitignore`: archivos que Git ignora (incluido `.env`)
