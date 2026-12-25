from pathlib import Path
from dataclasses import dataclass
import shutil

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp"},
    "Documents": {".pdf", ".docx", ".txt", ".md", ".xlsx"},
    "Videos": {".mp4", ".mkv", ".mov"},
    "Code": {".py", ".cpp", ".js", ".html", ".css", ".json"},
}

@dataclass
class FileInfo:
    path: Path
    name: str
    extension: str
    size_kb: float
    category: str

def get_category(ext: str)->str:
    for category, exts in CATEGORIES.items():
        if ext in exts:
            return category
    return "Others"
    
def scan_folder(folder: Path)->list[FileInfo]:
    files = []
    for item in folder.iterdir():
        if item.is_file():
            ext = item.suffix.lower()
            size_kb = item.stat().st_size/1024
            category = get_category(ext)
            
            files.append(FileInfo(item,item.name,ext,size_kb,category))
    return files

def organize_folder(folder: Path, files: list[FileInfo], dry_run: bool = True):
    for f in files:
        if dry_run is True:
            print(f"[DRY-RUN] {f.name} -> {f.category}/")
        else:
            dest_dir = folder / f.category
            dest_dir.mkdir(exist_ok=True)
            shutil.move(str(f.path), str(dest_dir / f.name))

def main():
    url = input("Nhập đường dẫn: ")
    folder = Path(url.strip().strip('"'))
    if not folder.exists() or not folder.is_dir():
        print("Lỗi tên thư mục")
        return
    
    files = scan_folder(folder)
    if not files:
        print("Ko có file nào")
        return
    
    counts = {}
    sizes = {}

    for f in files:
        counts[f.category] = counts.get(f.category,0) + 1
        sizes[f.category] = sizes.get(f.category,0) + f.size_kb
    
    for cat,count in counts.items():
        print(f"{cat}: {count} files ({sizes[cat]:,.1f} KB)")

    organize_folder(folder,files,dry_run=True)
    confirm = input("Xác nhận di chuyển thật?(Y/N): ")
    if confirm.lower() == "y": 
        organize_folder(folder,files,dry_run=False)
        print("Đã dọn xong!")

if __name__ == "__main__":
    main()