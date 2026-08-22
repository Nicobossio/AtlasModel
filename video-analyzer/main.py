from config import VIDEOS_DIR
from scanner import scan_videos


def main():
    print("=== VIDEO ANALYZER ===")
    print(f"\nAnalizando: {VIDEOS_DIR}\n")

    try:
        videos = scan_videos(VIDEOS_DIR)

        print(f"Videos encontrados: {len(videos)}\n")

        if not videos:
            print("No se encontraron videos.")
            return

        for index, video in enumerate(videos, start=1):
            print(f"{index}. {video}")

    except (FileNotFoundError, NotADirectoryError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()