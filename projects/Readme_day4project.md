# File Organizer

A small command-line script that tidies a messy folder. It looks at every file in the folder you give it and moves each one into a subfolder by type (images, documents, videos, and so on).

Built in Python with the standard library only (`sys`, `pathlib`). No packages to install.

## Before and after

```
my_folder/                       my_folder/
  photo1.jpg                       images/
  photo2.png                         photo1.jpg
  report.pdf          ->             photo2.png
  notes.txt                        documents/
  song.mp3                           report.pdf
  archive.xyz                        notes.txt
                                   audio/
                                     song.mp3
                                   other/
                                     archive.xyz
```

## How to run

1. Install Python 3.8 or newer.
2. Download `file_organizer.py`.
3. Run it with the path of the folder you want to tidy:

```
py file_organizer.py "E:/path/to/my_folder"
```

(On Mac or Linux, use `python3 file_organizer.py /path/to/my_folder`.)

Each file that is moved is printed on screen as `file -> destination folder`.

**Tip:** try it on a copy of a folder first.

## How it works

1. Reads the folder path from the command line (`sys.argv[1]`).
2. Lists everything in the folder with `Path.iterdir()`.
3. Skips subfolders, so only files are moved and running it twice is safe.
4. Takes each file's extension in lowercase (`photo.JPG` is treated as `.jpg`).
5. Looks the extension up in a dictionary that maps extensions to folder names. Anything not in the dictionary goes to `other`.
6. Creates the destination folder if it does not exist, then moves the file into it.

## Supported types

| Folder | Extensions |
|---|---|
| images | .jpg .jpeg .png .gif .bmp .webp .svg |
| documents | .pdf .doc .docx .txt .md .rtf .odt |
| spreadsheets | .xls .xlsx .csv |
| presentations | .ppt .pptx |
| audio | .mp3 .wav .flac .aac |
| videos | .mp4 .mkv .mov .avi |
| archives | .zip .rar .7z .tar .gz |
| code | .py .js .html .css .json |
| other | everything else |

Add your own by editing the `categories` dictionary at the top of the script.

## Known limits

- Only the top level of the folder is organized. Files inside subfolders are not touched.
- If a file with the same name already exists in the destination folder, the move may fail on Windows. Handling this is on the to-do list.
- There is no undo. Use a copy of the folder first.

## What I practised

Command-line arguments with `sys.argv`, the `pathlib` module, dictionaries (`dict.get`), loops, and moving files.

## Ideas for later

- A `--dry-run` option that only shows what would happen.
- Handle duplicate file names safely.
- Print a total at the end.
- Unit tests with `pytest`.