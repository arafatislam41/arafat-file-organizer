from pathlib import Path


def scan_folder(folder_path):
    """Scan a folder and collect file information."""

    folder = Path(folder_path)

    if not folder.exists():
        raise FileNotFoundError(
            f"Folder not found: {folder}"
        )

    if not folder.is_dir():
        raise NotADirectoryError(
            f"Not a directory: {folder}"
        )

    files = []

    for item in folder.rglob("*"):

        if not item.is_file():
            continue

        try:
            size = item.stat().st_size

            files.append(
                {
                    "name": item.name,
                    "path": str(item),
                    "extension": item.suffix.lower(),
                    "size": size,
                }
            )

        except (PermissionError, OSError):
            continue

    return files


def display_scan_results(files):
    """Display scanned file information."""

    print("\n" + "=" * 70)
    print("                    FILE SCANNER")
    print("=" * 70)

    print(f"{'Files Found':<22}: {len(files)}")

    if not files:
        print("\n[!] No files found.")
        print("=" * 70)
        return

    print("-" * 70)

    for index, file in enumerate(files, start=1):

        size_mb = file["size"] / (1024 ** 2)

        print(
            f"{index:>4}. "
            f"{file['name']:<35} "
            f"{size_mb:>8.2f} MB"
        )

    print("=" * 70)


if __name__ == "__main__":

    from analyzer import (
        analyze_files,
        display_analysis
    )

    target = input(
        "Enter folder path to scan: "
    ).strip()

    try:

        scanned_files = scan_folder(target)

        display_scan_results(
            scanned_files
        )

        analysis = analyze_files(
            scanned_files
        )

        display_analysis(
            analysis
        )

    except Exception as error:

        print(
            f"\n[!] Error: {error}"
        )