from pathlib import Path
from collections import defaultdict
import hashlib

root = Path(__file__).resolve().parent

classes = {
    "Beverage_Can": ["Metal/beverage_cans"],
    "Beverage_Carton": [
        "Paper_Cardboard/tetra_pak",
        "Paper_Cardboard/carton"
    ],
    "Plastic_Bottle": ["Plastics/plastic_bottle"]
}

image_types = {".jpg", ".jpeg", ".png", ".webp"}
hashes = defaultdict(list)
counts = defaultdict(int)

def file_hash(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

for split in ("train", "val", "test"):
    for label, folders in classes.items():
        for folder in folders:
            directory = root / split / folder

            if not directory.is_dir():
                raise SystemExit(f"Missing folder: {directory}")

            for path in directory.iterdir():
                if path.is_file() and path.suffix.lower() in image_types:
                    counts[(split, label)] += 1
                    hashes[file_hash(path)].append((split, str(path)))

conflicts = [
    paths for paths in hashes.values()
    if len({split for split, _ in paths}) > 1
]

print("\n=== GWD OBJECT DATASET AUDIT ===")

for split in ("train", "val", "test"):
    print(f"\n{split.upper()}")
    for label in classes:
        print(f"  {label}: {counts[(split, label)]}")

print("\nTotal images:", sum(counts.values()))
print("Exact duplicate groups across splits:", len(conflicts))

for group in conflicts[:5]:
    print("\nDuplicate found:")
    for split, path in group:
        print(f"  {split}: {path}")

print("\nAudit completed.")
