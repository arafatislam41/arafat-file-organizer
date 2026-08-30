import os
import time

from scanner import scan_folder, display_scan_results
from analyzer import analyze_files, display_analysis
from organizer import organize_folder, display_organization


VERSION = "1.0"


def print_header():
    print("=" * 70)
    print("                    ARAFAT FILE ORGANIZER")
    print(f"                         VERSION {VERSION}")
    print("=" * 70)


def get_folder():
    folder = input("\nEnter folder path: ").strip().strip('"')

    if not os.path.isdir(folder):
        raise FileNotFoundError(
            f"Folder not found: {folder}"
        )

    return os.path.abspath(folder)


def main():
    start_time = time.perf_counter()

    print_header()

    try:
        folder = get_folder()

        print(f"\n[+] Selected folder:")
        print(f"    {folder}")

        print("\n[1/4] Scanning files...")

        files = scan_folder(folder)
        display_scan_results(files)

        print("\n[2/4] Analyzing files...")

        analysis = analyze_files(files)
        display_analysis(analysis)

        print("\n[3/4] Organization preview...")

        preview = organize_folder(
            folder,
            dry_run=True
        )

        display_organization(
            preview,
            dry_run=True
        )

        print("\n" + "=" * 70)
        print("                    ORGANIZATION")
        print("=" * 70)

        if not preview:
            print("No files available to organize.")

        else:
            choice = input(
                "\nMove these files into category folders? [y/N]: "
            ).strip().lower()

            if choice in ("y", "yes"):

                print("\n[4/4] Organizing files...")

                results = organize_folder(
                    folder,
                    dry_run=False
                )

                display_organization(
                    results,
                    dry_run=False
                )

            else:
                print("\n[!] Operation cancelled.")

        elapsed = time.perf_counter() - start_time

        print(
            f"\n[+] Completed in {elapsed:.2f} seconds."
        )

    except KeyboardInterrupt:
        print("\n\n[!] Operation cancelled by user.")

    except Exception as error:
        print(f"\n[!] Error: {error}")


if __name__ == "__main__":
    main()
