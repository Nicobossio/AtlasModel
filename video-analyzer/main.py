from config import BASE_DIR, VIDEOS_DIR, PROJECTS_DIR


def main():
    print("=== VIDEO ANALYZER ===")

    print(f"\nProyecto: {BASE_DIR}")
    print(f"Videos: {VIDEOS_DIR}")
    print(f"Proyectos: {PROJECTS_DIR}")

    print("\nSistema iniciado correctamente.")


if __name__ == "__main__":
    main()