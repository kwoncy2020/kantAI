import re, shutil, os
from pathlib import Path

directory = Path(".")
remove_extensions = {".srt"}  # automatic downloaded srt
# remove_extensions = {".txt", ".json", ".tmp"}

trash_dir = directory / "trash"
trash_dir.mkdir(parents=True, exist_ok=True)

# for path in directory.rglob("*"):
for path in directory.iterdir():
    if not path.is_file():
        continue

    match = re.search(r"Episode (\d{3,4}).srt", path.name)
    if match:
        if path.suffix.lower() in remove_extensions:
                destination = trash_dir / path.name
        
                shutil.move(str(path), str(destination))
                print(f"{path.name} Moved to {str(trash_dir)}")
        continue
    
    match = re.search(r".*Episode (\d{3,4})(.*)", path.stem)
    if match:
        # new_stem = re.sub(r".*Episode (\d+)(.*)", r"e \1\2", path.stem)
        if path.suffix == ".mp4":
            new_stem = f"e_{match.group(1)}{match.group(2)}"
            new_path = path.with_stem(new_stem)
            path.rename(new_path)
            print(f"{path.stem} -> {new_stem}")



if __name__ == "__main__" :
    wd = "/home/w-304/Downloads/make_subtitles"
    os.chdir(wd)