from pathlib import Path

from config import VIDEO_EXTENSIONS


def scan_videos(folder: Path) -> list[Path]:
    """
    Busca de forma recursiva todos los archivos de video
    dentro de una carpeta y sus subcarpetas.

    Args:
        folder: Carpeta que se desea analizar.

    """

    folder = Path(folder)

    if not folder.exists():
        raise FileNotFoundError(
            f"La carpeta no existe: {folder}"
        )

    if not folder.is_dir():
        raise NotADirectoryError(
            f"La ruta no es una carpeta: {folder}"
        )

    videos = []

    for file in folder.rglob("*"):
        if file.is_file() and file.suffix.lower() in VIDEO_EXTENSIONS:
            videos.append(file)

    return sorted(videos)