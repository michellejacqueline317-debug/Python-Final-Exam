from src.services.library_service import LibraryService
from src.ui.menu import LibraryMenu


def main() -> None:
    """Main application entry point."""
    service = LibraryService(data_dir="data")
    menu = LibraryMenu(service=service)
    menu.run()


if __name__ == "__main__":
    main()
