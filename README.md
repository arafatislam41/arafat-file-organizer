\# 📁 Arafat File Organizer



<p align="center">

&#x20; <b>🗂️ Smart File Scanner, Analyzer \& Organizer for Windows</b>

</p>



<p align="center">

&#x20; <img src="https://img.shields.io/badge/Python-3.14+-3776AB?style=for-the-badge\&logo=python\&logoColor=white">

&#x20; <img src="https://img.shields.io/badge/Version-2.0-success?style=for-the-badge">

&#x20; <img src="https://img.shields.io/badge/Platform-Windows-blue?style=for-the-badge">

</p>



\---



\## 🚀 About



\*\*Arafat File Organizer\*\* is a lightweight command-line utility designed to scan, analyze, organize, and manage files on a Windows PC.



It helps users understand what's inside a folder and safely organize files into meaningful categories.



Version \*\*2.0\*\* adds advanced analysis, duplicate detection, large-file detection, empty-folder detection, extension statistics, reports, and safe organization features.



\---



\## ✨ Features



\### 🔍 File Scanner



\* Scan any accessible folder

\* Recursive file scanning

\* File name detection

\* File extension detection

\* File size calculation

\* Safe handling of invalid paths



\### 📊 File Analyzer



Groups files into categories such as:



\* Documents

\* Images

\* Videos

\* Audio

\* Archives

\* Programs

\* Shortcuts

\* Others



Displays:



\* Number of files

\* Total size

\* Category statistics



\### 🗂️ Smart File Organizer



Automatically categorizes files and can move them into organized folders.



Example:



```text

Documents/

Images/

Videos/

Audio/

Archives/

Programs/

Shortcuts/

Others/

```



The application uses a confirmation step before moving files.



\### 🧹 Duplicate Finder



Detects duplicate files using file content/hash comparison.



Useful for finding:



\* Duplicate documents

\* Duplicate images

\* Duplicate videos

\* Duplicate downloads



\### 📦 Large File Finder



Finds unusually large files so users can identify storage-consuming data.



\### 📁 Empty Folder Finder



Scans for empty directories that may no longer be needed.



\### 🔤 Extension Analyzer



Provides statistics based on file extensions.



Example:



```text

.jpg    → 120 files

.pdf    → 45 files

.mp4    → 30 files

.zip    → 18 files

```



\### ↩️ Safe Organization



Files are not moved automatically without confirmation.



The application supports a \*\*dry-run style preview\*\* before organization.



Example:



```text

File                                    Category

\----------------------------------------------------------------------

example.pdf                             Documents

photo.jpg                               Images

movie.mp4                               Videos

```



Then:



```text

Move these files into category folders? \[y/N]:

```



\### 📝 Reports



The project can generate structured reports for analysis and record keeping.



Supported report formats can include:



\* JSON

\* CSV



\### 🛡️ Safety



The project is designed to avoid accidental file operations.



Important safety features include:



\* Folder existence validation

\* Confirmation before moving files

\* Dry-run preview

\* Category-based organization

\* Error handling



\---



\## 📂 Project Structure



```text

arafat-file-organizer/

│

├── src/

│   ├── main.py

│   ├── scanner.py

│   ├── analyzer.py

│   ├── organizer.py

│   ├── duplicate.py

│   ├── large\_files.py

│   ├── empty\_folders.py

│   ├── extension\_analyzer.py

│   └── report.py

│

├── requirements.txt

├── .gitignore

└── README.md

```



> The exact module list may change as the project evolves.



\---



\## ⚙️ Requirements



\* Windows 10/11

\* Python 3.14+

\* pip

\* Virtual environment recommended



\---



\## 🔧 Installation



Clone the repository:



```powershell

git clone https://github.com/arafatislam41/arafat-file-organizer.git

```



Enter the project directory:



```powershell

cd arafat-file-organizer

```



Create a virtual environment:



```powershell

python -m venv .venv

```



Activate it:



```powershell

.\\.venv\\Scripts\\Activate.ps1

```



Install dependencies:



```powershell

pip install -r requirements.txt

```



\---



\## ▶️ Usage



Run the main application:



```powershell

python .\\src\\main.py

```



The application will guide you through the available operations.



\---



\## 🔍 Scan a Folder



The scanner can also be run directly:



```powershell

python .\\src\\scanner.py

```



Enter a folder path when prompted:



```text

Enter folder path to scan:

```



Example:



```text

C:\\Users\\iamar\\Desktop

```



\---



\## 🗂️ Organize Files



Run:



```powershell

python .\\src\\organizer.py

```



Enter the target folder:



```text

Enter folder path to organize:

```



The program first displays the planned organization.



Example:



```text

======================================================================

&#x20;                   FILE ORGANIZER

======================================================================

File                                    Category

\----------------------------------------------------------------------

example.pdf                             Documents

photo.jpg                               Images

\----------------------------------------------------------------------

\[DRY RUN] No files were moved.

```



You can then confirm:



```text

Move these files into category folders? \[y/N]:

```



Press:



```text

y

```



to proceed.



Press:



```text

n

```



or simply Enter to cancel.



\---



\## 🧪 Error Handling



Invalid folders are detected safely.



Example:



```text

Enter folder path to scan: abc



\[!] Error: Folder not found: abc

```



This prevents the program from continuing with an invalid location.



\---



\## 📈 Version 2.0



\### What's New



Version 2.0 focuses on making the project more than a simple file-moving script.



Added functionality includes:



\* Advanced file scanning

\* File categorization

\* File analysis

\* Smart organization

\* Duplicate detection

\* Large-file detection

\* Empty-folder detection

\* Extension analysis

\* Dry-run preview

\* Confirmation before file movement

\* Report generation

\* Improved error handling

\* Modular project architecture



\---



\## 🎯 Project Goals



The long-term goal of \*\*Arafat File Organizer\*\* is to become a complete lightweight PC file-management and cleanup utility.



Planned improvements may include:



\* GUI interface

\* Better duplicate management

\* File preview

\* Advanced search

\* Undo organization

\* Storage visualization

\* Scheduled cleanup

\* Configurable categories

\* Custom organization rules

\* Improved reporting



\---



\## ⚠️ Disclaimer



This software performs file-system operations.



Always review the files shown in the preview before confirming an organization operation.



Do not run file-management operations on system-critical directories unless you understand exactly what the operation will do.



\---



\## 👨‍💻 Author



\*\*Arafat Islam\*\*



GitHub:



`https://github.com/arafatislam41`



\---



\## 📄 License



This project is currently provided for personal and educational use.



A formal open-source license may be added in a future release.



\---



<p align="center">

&#x20; Made with ❤️ and Python

</p>



