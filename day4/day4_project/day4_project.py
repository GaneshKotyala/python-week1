import sys
from pathlib import Path

folder = Path(sys.argv[1])
l = list(folder.iterdir())
for i in l :
    if i.is_file():
        if Path(i).suffix.lower() == ".jpg" or Path(i).suffix == ".png" :
            dest = folder / "images"
            dest.mkdir(exist_ok=True)
            i.rename(dest / i.name)
        if Path(i).suffix.lower() == ".pdf" :
            dest2 = folder / "docs"
            dest2.mkdir(exist_ok=True)
            i.rename(dest2 / i.name)