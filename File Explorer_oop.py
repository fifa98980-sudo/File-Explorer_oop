from pathlib import Path
import shutil
import stat


class FileExplorer:
    def __init__(self, start_path=None):
        self.current_path = Path(start_path) if start_path else Path.cwd()

    def change_directory(self, name):
        target = self.current_path / name
        if target.exists() and target.is_dir():
            self.current_path = target
        else:
            print("Directory not found.")

    def go_back(self):
        if self.current_path.parent != self.current_path:
            self.current_path = self.current_path.parent


class FileViewer:
    @staticmethod
    def list_items(path: Path):
        print(f"\nCurrent path: {path}\n")
        for item in path.iterdir():
            tag = "[DIR]" if item.is_dir() else "[FILE]"
            print(f"{tag} {item.name}")

    @staticmethod
    def tree_view(path: Path, level=0, max_depth=2):
        if level > max_depth:
            return
        for item in path.iterdir():
            prefix = "  " * level
            print(f"{prefix}- {item.name}")
            if item.is_dir():
                FileViewer.tree_view(item, level + 1, max_depth)

    @staticmethod
    def info(path: Path):
        mode = path.stat().st_mode
        print("\nInfo:")
        print(f"Name: {path.name}")
        print(f"Type: {'Directory' if path.is_dir() else 'File'}")
        if path.is_file():
            print(f"Size: {path.stat().st_size} bytes")
        print(f"Readable: {bool(mode & stat.S_IRUSR)}")
        print(f"Writable: {bool(mode & stat.S_IWUSR)}")
        print(f"Executable: {bool(mode & stat.S_IXUSR)}")


class FileOperations:
    @staticmethod
    def create_file(path: Path):
        if path.exists():
            print("File already exists.")
            return
        path.touch()
        print("File created.")

    @staticmethod
    def create_folder(path: Path):
        if path.exists():
            print("Folder already exists.")
            return
        path.mkdir()
        print("Folder created.")

    @staticmethod
    def delete(path: Path):
        if not path.exists():
            print("Item not found.")
            return
        if path.is_dir():
            try:
                path.rmdir()
            except OSError:
                print("Directory not empty.")
                return
        else:
            path.unlink()
        print("Deleted successfully.")

    @staticmethod
    def copy(src: Path, dest: Path):
        if not src.exists():
            print("Source not found.")
            return
        if src.is_file():
            shutil.copy2(src, dest)
        else:
            shutil.copytree(src, dest)
        print("Copied successfully.")

    @staticmethod
    def move(src: Path, dest: Path):
        if not src.exists():
            print("Source not found.")
            return
        shutil.move(str(src), str(dest))
        print("Moved successfully.")

    @staticmethod
    def search(path: Path, keyword):
        print("\nSearch results:")
        for item in path.rglob("*"):
            if keyword.lower() in item.name.lower():
                print(item)


def main():
    explorer = FileExplorer()

    while True:
        print("\n--- Advanced File Explorer ---")
        print("1. List items")
        print("2. Change directory")
        print("3. Go back")
        print("4. Tree view")
        print("5. Create file")
        print("6. Create folder")
        print("7. Delete item")
        print("8. Copy item")
        print("9. Move item")
        print("10. Search")
        print("11. Show info")
        print("12. Exit")

        choice = input("Choose: ").strip()
        base = explorer.current_path

        if choice == "1":
            FileViewer.list_items(base)
        elif choice == "2":
            explorer.change_directory(input("Folder name: "))
        elif choice == "3":
            explorer.go_back()
        elif choice == "4":
            FileViewer.tree_view(base)
        elif choice == "5":
            FileOperations.create_file(base / input("File name: "))
        elif choice == "6":
            FileOperations.create_folder(base / input("Folder name: "))
        elif choice == "7":
            FileOperations.delete(base / input("Item name: "))
        elif choice == "8":
            src = base / input("Source name: ")
            dest = Path(input("Destination path: "))
            FileOperations.copy(src, dest)
        elif choice == "9":
            src = base / input("Source name: ")
            dest = Path(input("Destination path: "))
            FileOperations.move(src, dest)
        elif choice == "10":
            FileOperations.search(base, input("Keyword: "))
        elif choice == "11":
            FileViewer.info(base / input("Item name: "))
        elif choice == "12":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
