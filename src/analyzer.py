from collections import defaultdict


FILE_CATEGORIES = {
    "Images": {
        ".jpg", ".jpeg", ".png", ".gif",
        ".bmp", ".webp", ".svg", ".ico",
        ".tiff", ".raw"
    },

    "Videos": {
        ".mp4", ".mkv", ".avi", ".mov",
        ".wmv", ".flv", ".webm", ".m4v"
    },

    "Audio": {
        ".mp3", ".wav", ".flac", ".aac",
        ".ogg", ".m4a", ".wma"
    },

    "Documents": {
        ".pdf", ".doc", ".docx", ".xls",
        ".xlsx", ".ppt", ".pptx", ".odt",
        ".ods", ".odp"
    },

    "Text": {
        ".txt", ".md", ".csv", ".log",
        ".json", ".xml", ".yaml", ".yml"
    },

    "Archives": {
        ".zip", ".rar", ".7z", ".tar",
        ".gz", ".bz2", ".xz"
    },

    "Programs": {
        ".exe", ".msi", ".bat", ".cmd",
        ".ps1", ".sh"
    },

    "Web": {
        ".html", ".htm", ".css",
        ".js", ".ts", ".php"
    },
}


def get_category(extension):
    """Return category for a file extension."""

    extension = extension.lower()

    for category, extensions in FILE_CATEGORIES.items():

        if extension in extensions:
            return category

    return "Others"


def analyze_files(files):
    """Analyze scanned files by category."""

    categories = defaultdict(
        lambda: {
            "count": 0,
            "size": 0
        }
    )

    for file in files:

        category = get_category(
            file["extension"]
        )

        categories[category]["count"] += 1
        categories[category]["size"] += file["size"]

    return dict(categories)


def format_size(size):
    """Convert bytes into readable size."""

    if size < 1024:
        return f"{size} B"

    if size < 1024 ** 2:
        return f"{size / 1024:.2f} KB"

    if size < 1024 ** 3:
        return f"{size / (1024 ** 2):.2f} MB"

    return f"{size / (1024 ** 3):.2f} GB"


def display_analysis(categories):
    """Display file analysis."""

    print("\n" + "=" * 70)
    print("                    FILE ANALYSIS")
    print("=" * 70)

    if not categories:
        print("[!] No files to analyze.")
        print("=" * 70)
        return

    print(
        f"{'Category':<20}"
        f"{'Files':>12}"
        f"{'Total Size':>20}"
    )

    print("-" * 70)

    total_files = 0
    total_size = 0

    for category, data in sorted(
        categories.items()
    ):

        print(
            f"{category:<20}"
            f"{data['count']:>12}"
            f"{format_size(data['size']):>20}"
        )

        total_files += data["count"]
        total_size += data["size"]

    print("-" * 70)

    print(
        f"{'TOTAL':<20}"
        f"{total_files:>12}"
        f"{format_size(total_size):>20}"
    )

    print("=" * 70)