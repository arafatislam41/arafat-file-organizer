# Arafat File Organizer

Preview how a folder would look if you sorted its files by type. The Python command-line tool lists the files, totals their sizes by category and asks before moving anything.

## Try it on a copy of a folder

Use Python 3 and Git. The program uses only the Python standard library.

```powershell
git clone https://github.com/arafatislam41/arafat-file-organizer.git
cd arafat-file-organizer
python src/main.py
```

1. Enter the path to a test folder when prompted.
2. Review the **File Analysis** summary and the **File Organizer** preview. The preview shows the destination category for each file.
3. Press **Enter** to cancel. Type `y` or `yes` to move the files into subfolders.

> [!IMPORTANT]
> The scan includes nested folders. The move applies only to files directly inside the selected folder. There is no automatic undo. Avoid system directories and active project folders.

## Example

If you select a folder containing these items, the organizer handles them as follows.

| Before | After confirmation |
| --- | --- |
| `lecture.pdf` | `Documents/lecture.pdf` |
| `photo.jpg` | `Images/photo.jpg` |
| `main.c` | `Code/main.c` |
| `notes/outline.txt` | Stays in its existing subfolder |

If `Images/photo.jpg` already exists, the organizer tries `photo_1.jpg`, then `photo_2.jpg`, until it finds an unused name. Unrecognized extensions go into `Others/`.

## Run a single step

| Command | Result |
| --- | --- |
| `python src/scanner.py` | List files recursively and show counts and sizes by type. |
| `python src/organizer.py` | Preview destinations without moving files. |

The [analyzer](src/analyzer.py) and [organizer](src/organizer.py) have separate category lists. For example, the analysis counts a CSV file as text and the organizer puts it in `Documents/`. Use the preview to check actual destinations.

## Author and use

[Arafat Islam](https://github.com/arafatislam41) · Provided for personal and educational use. No formal open-source license has been added.
