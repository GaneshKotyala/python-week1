import sys
from pathlib import Path

if len(sys.argv) != 2 :
    sys.exit("Usage: python file_organizer.py <folder>")
folder = Path(sys.argv[1].strip().strip('"').lstrip("\u202a"))
if not folder.is_dir() :
    sys.exit("Folder not found")
l = list(folder.iterdir())
categories = {
    "images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".svg"],
    "documents": [".pdf", ".doc", ".docx", ".txt", ".md", ".rtf", ".odt"],
    "spreadsheets": [".xls", ".xlsx", ".csv"],
    "presentations": [".ppt", ".pptx"],
    "audio": [".mp3", ".wav", ".flac", ".aac"],
    "videos": [".mp4", ".mkv", ".mov", ".avi"],
    "archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "code": [".py", ".js", ".html", ".css", ".json"],
}

types = {}
for folder_name, extensions in categories.items():
    for ext in extensions:
        types[ext] = folder_name
count = 0  
for i in l :
    if i.is_file():

        x = types.get(Path(i).suffix.lower(),"other")
        dest = folder/x
        dest.mkdir(exist_ok=True)
        if (dest / i.name).exists():
            print(f"{i.name} skipped because a file eith this name already exists in {dest}")
        else :
            print(i, "->", dest)
            i.rename(dest/i.name)
            count += 1
print(f"Moved {count} files")
