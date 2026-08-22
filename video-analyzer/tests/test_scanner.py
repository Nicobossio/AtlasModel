from pathlib import Path

import pytest

from scanner import scan_videos


def test_scan_videos_finds_supported_files(tmp_path):
    """
    Debe encontrar únicamente archivos
    con extensiones de video soportadas.
    """

    (tmp_path / "video1.mp4").touch()
    (tmp_path / "video2.mov").touch()
    (tmp_path / "image.jpg").touch()

    videos = scan_videos(tmp_path)

    assert len(videos) == 2


def test_scan_videos_searches_recursively(tmp_path):
    """
    Debe buscar videos dentro de subcarpetas.
    """

    subfolder = tmp_path / "event"
    subfolder.mkdir()

    (subfolder / "video.mp4").touch()

    videos = scan_videos(tmp_path)

    assert len(videos) == 1
    assert videos[0].name == "video.mp4"


def test_scan_videos_accepts_uppercase_extensions(tmp_path):
    """
    Debe reconocer extensiones en mayúsculas.
    """

    (tmp_path / "VIDEO.MOV").touch()

    videos = scan_videos(tmp_path)

    assert len(videos) == 1


def test_scan_videos_raises_error_for_missing_folder(tmp_path):
    """
    Debe generar un error si la carpeta no existe.
    """

    missing_folder = tmp_path / "does_not_exist"

    with pytest.raises(FileNotFoundError):
        scan_videos(missing_folder)