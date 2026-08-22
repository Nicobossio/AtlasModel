from pathlib import Path


# Directorio principal del proyecto
BASE_DIR = Path(__file__).resolve().parent


# Directorios
# El base dir lo que hace es tomar el directorio actual en donde se encuentra el proyecto
# Por lo cual no es necesario estar cambiando rutas

INPUT_DIR = BASE_DIR / "input"
VIDEOS_DIR = INPUT_DIR / "videos"

PROJECTS_DIR = BASE_DIR / "projects"
DATA_DIR = BASE_DIR / "data"
TESTS_DIR = BASE_DIR / "tests"


# Extensiones soportadas inicialmente
VIDEO_EXTENSIONS = {
    ".mp4",
    ".mov",
    ".avi",
    ".mkv",
    ".m4v",
    ".webm"
}