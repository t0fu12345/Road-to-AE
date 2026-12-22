from dataclasses import dataclass

@dataclass
class FileInfo:
    name: str
    extension: str
    size_kb: float

    def is_large(self)->bool:
        return self.size_kb >= 1024
    
    def __str__(self)->str:
        return f"{"[LỚN]" if self.is_large() else ""} {self.name} ({self.size_kb:,.1f} KB)"

files = [
    FileInfo("anh.jpg", ".jpg", 250.5),
    FileInfo("video.mp4", ".mp4", 2500.0),
    FileInfo("main.py", ".py", 12.3)
]

for file in files:
    print(file)

large_files = [file for file in files if file.is_large()]
for file in large_files:
    print(file)