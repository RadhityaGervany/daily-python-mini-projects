
from pathlib import Path
import argparse
import shutil

FILE_CATEGORIES = {
    "Documents": [".pdf", ".doc", ".docx", ".txt"],
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Spreadsheets": [".csv", ".xls", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".mov"],
    "Audio": [".mp3", ".wav", ".m4a"],
    "Code": [".py", ".js", ".html", ".css", ".sql"],
}


def get_category(extension):
    """Determine the category based on file extension."""
    extension = extension.lower()

    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category

    return "Others"


def get_unique_destination(destination):
    """Generate a unique filename if the destination already exists."""
    if not destination.exists():
        return destination

    counter = 1

    while True:
        new_name = (
            f"{destination.stem}_{counter}"
            f"{destination.suffix}"
        )
        new_destination = destination.with_name(new_name)

        if not new_destination.exists():
            return new_destination

        counter += 1


def organize_folder(folder_path, apply=False):
    """Organize files inside the selected folder."""
    folder = Path(folder_path).expanduser().resolve()

    if not folder.exists() or not folder.is_dir():
        raise ValueError("The selected folder does not exist.")

    files = [
        item for item in folder.iterdir()
        if item.is_file()
    ]

    if not files:
        print("No files found.")
        return

    print("\n=== FILE ORGANIZER ===")
    print(f"Target folder: {folder}")
    print(f"Total files: {len(files)}")

    moved_count = 0

    for file in files:
        category = get_category(file.suffix)
        destination_folder = folder / category

        destination = get_unique_destination(
            destination_folder / file.name
        )

        print(
            f"{file.name} -> "
            f"{category}/{destination.name}"
        )

        if apply:
            destination_folder.mkdir(
                parents=True,
                exist_ok=True
            )

            shutil.move(str(file), str(destination))
            moved_count += 1

    if apply:
        print(f"\nSuccessfully organized {moved_count} files.")
    else:
        print("\nPreview only. No files were moved.")
        print("Use --apply to perform the operation.")


def main():
    parser = argparse.ArgumentParser(
        description="Organize files by extension."
    )

    parser.add_argument(
        "folder",
        help="Path to the folder you want to organize."
    )

    parser.add_argument(
        "--apply",
        action="store_true",
        help="Actually move the files."
    )

    args = parser.parse_args()

    try:
        organize_folder(args.folder, apply=args.apply)
    except (ValueError, OSError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
