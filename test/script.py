from pathlib import Path


def list_and_read_files():
    """Iterates through the current directory and prints file contents."""
    current_dir = Path.cwd()
    current_file = Path(__file__).name

    print(f"Files in {current_dir}:")

    # Use iterdir() to grab all items in the directory
    for filepath in current_dir.iterdir():
        # Skip the script itself
        if filepath.name == current_file:
            continue

        print(f" - {filepath.name}")

        # Check if it's a file before trying to read
        if filepath.is_file():
            try:
                content = filepath.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                content = filepath.read_text(encoding="utf-16")

            print(f"   Content: {content.strip()}")


if __name__ == "__main__":
    list_and_read_files()
