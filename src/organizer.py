import os
import shutil


CATEGORIES = {
    "Images": [
        ".jpg", ".jpeg", ".png", ".gif", ".bmp",
        ".webp", ".svg", ".ico", ".tiff"
    ],

    "Videos": [
        ".mp4", ".mkv", ".avi", ".mov", ".wmv",
        ".flv", ".webm", ".m4v"
    ],

    "Audio": [
        ".mp3", ".wav", ".flac", ".aac",
        ".ogg", ".m4a", ".wma"
    ],

    "Documents": [
        ".pdf", ".doc", ".docx", ".txt", ".rtf",
        ".odt", ".xls", ".xlsx", ".csv",
        ".ppt", ".pptx"
    ],

    "Archives": [
        ".zip", ".rar", ".7z", ".tar",
        ".gz", ".bz2"
    ],

    "Programs": [
        ".exe", ".msi", ".bat", ".cmd",
        ".com", ".scr"
    ],

    "Code": [
        ".py", ".js", ".ts", ".html", ".css",
        ".cpp", ".c", ".h", ".java", ".php",
        ".json", ".xml", ".sql", ".sh"
    ],

    "Shortcuts": [
        ".lnk", ".url"
    ],
}


def get_category(filename):
    """Determine category from file extension."""

    extension = os.path.splitext(filename)[1].lower()

    for category, extensions in CATEGORIES.items():
        if extension in extensions:
            return category

    return "Others"


def organize_folder(folder_path, dry_run=True):
    """Organize files inside a folder."""

    if not os.path.isdir(folder_path):
        raise FileNotFoundError(
            f"Folder not found: {folder_path}"
        )

    results = []

    for filename in os.listdir(folder_path):

        source = os.path.join(folder_path, filename)

        # Ignore folders
        if not os.path.isfile(source):
            continue

        category = get_category(filename)

        destination_folder = os.path.join(
            folder_path,
            category
        )

        destination = os.path.join(
            destination_folder,
            filename
        )

        # Avoid moving files that are already inside
        # an organizer category folder.
        if os.path.abspath(source) == os.path.abspath(destination):
            continue

        if dry_run:
            results.append({
                "file": filename,
                "category": category,
                "source": source,
                "destination": destination,
                "moved": False
            })

        else:

            os.makedirs(
                destination_folder,
                exist_ok=True
            )

            # Prevent overwriting existing files
            if os.path.exists(destination):

                base, extension = os.path.splitext(filename)

                counter = 1

                while True:

                    new_name = (
                        f"{base}_{counter}"
                        f"{extension}"
                    )

                    destination = os.path.join(
                        destination_folder,
                        new_name
                    )

                    if not os.path.exists(destination):
                        break

                    counter += 1

            shutil.move(source, destination)

            results.append({
                "file": filename,
                "category": category,
                "source": source,
                "destination": destination,
                "moved": True
            })

    return results


def display_organization(results, dry_run=True):
    """Display organization results."""

    print("\n" + "=" * 70)
    print("                    FILE ORGANIZER")
    print("=" * 70)

    if not results:
        print("No files found to organize.")
        print("=" * 70)
        return

    print(
        f"{'File':<40}"
        f"{'Category':<20}"
    )

    print("-" * 70)

    for item in results:

        filename = item["file"]

        if len(filename) > 38:
            filename = filename[:35] + "..."

        print(
            f"{filename:<40}"
            f"{item['category']:<20}"
        )

    print("-" * 70)

    if dry_run:
        print("[DRY RUN] No files were moved.")
    else:
        print("[+] Files organized successfully.")

    print(f"Total Files : {len(results)}")
    print("=" * 70)


if __name__ == "__main__":

    folder = input(
        "Enter folder path to organize: "
    ).strip()

    try:

        # First run in preview mode.
        results = organize_folder(
            folder,
            dry_run=True
        )

        display_organization(
            results,
            dry_run=True
        )

    except Exception as error:

        print(
            f"\n[!] Error: {error}"
        )