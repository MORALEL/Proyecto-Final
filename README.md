# Explorador de Películas con Flask y TMDB

Aplicación web para buscar y explorar películas usando la API de TheMovieDB (TMDB).

## Requisitos

- Python 3.8 o superior
- Cuenta gratuita en TMDB
- Clave API de TMDB (v3)

## Instalación

1. Clona el repositorio o copia los archivos del proyecto.

2. Instala las dependencias necesarias:


pip install flask requests

# Crea un archivo `config.py` con la clave API:

```python
TMDB_API_KEY = "c909f439ba90feee1a97213abd75068e"

Ejecución
En la terminal, dentro del proyecto:

python app.py

Luego abre tu navegador en:

http://localhost:5000

# Funcionalidades
Ver películas populares
Buscar películas por título
Filtrar por género
Ver detalles completos de cada película (título, sinopsis, imagen, valoración, géneros, elenco)


mi_proyecto_peliculas/
├── app.py                 # Archivo principal de Flask
├── config.py              # Clave API
├── tmdb_client.py         # Cliente para consumir la API de TMDB
├── models.py              # Clases como Movie
├── templates/             # Vistas HTML
│   ├── index.html
│   ├── search_results.html
│   └── movie_details.html
├── static/                # Archivos CSS, JS, imágenes
│   └── style.css
└── README.md              # Este archivo