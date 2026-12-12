from pathlib import Path
import hashlib
from ultralytics import YOLO

ROOT = Path(__file__).resolve().parent
DATASET = ROOT / "GWD_smartbin_17class"
PROJECT = ROOT / "runs" / "classify"
RUN_NAME = "gwd_smartbin_17class_v1"

EXPECTED = {
    "train": 9647,
    "val": 1201,
    "test": 1214,
}

EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}

def checksum(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def verify_dataset():
    if not DATASET.is_dir():
        raise SystemExit(f"Dataset missing: {DATASET}")

    classes = sorted(
        p.name for p in (DATASET / "train").iterdir()
        if p.is_dir()
    )

    if len(classes) != 17:
        raise SystemExit(f"Expected 17 classes, found {len(classes)}")

    print("\nClasses:", classes, flush=True)

    seen = {}
    conflicts = []
    scanned = 0

    for split in ("train", "val", "test"):
        split_dir = DATASET / split

        actual_classes = {
            p.name for p in split_dir.iterdir()
            if p.is_dir()
        }

        if actual_classes != set(classes):
            raise SystemExit(
                f"Class folders do not match in {split}"
            )

        total = 0

        for label in classes:
            folder = split_dir / label

            files = [
                p for p in folder.iterdir()
                if p.is_file()
                and p.suffix.lower() in EXTENSIONS
            ]

            if not files:
                raise SystemExit(f"Empty class: {split}/{label}")

            total += len(files)

            for path in files:
                digest = checksum(path)
                previous = seen.get(digest)

                if previous:
                    old_split, old_label, old_path = previous

                    if old_split != split or old_label != label:
                        conflicts.append(
                            (old_path, path)
                        )
                else:
                    seen[digest] = (split, label, path)

                scanned += 1

                if scanned % 2000 == 0:
                    print(
                        f"Checked {scanned} images...",
                        flush=True
                    )

        print(
            f"{split}: {total} images",
            flush=True
        )

        if total != EXPECTED[split]:
            raise SystemExit(
                f"Unexpected {split} count: {total}"
            )

    print(
        "\nDuplicate/label conflicts:",
        len(conflicts),
        flush=True
    )

    if conflicts:
        for first, second in conflicts[:5]:
            print(f"\nFirst: {first}\nSecond: {second}")

        raise SystemExit(
            "Dataset verification failed. "
            "Training was not started."
        )

    print("\nDataset verification passed.", flush=True)

if __name__ == "__main__":
    if (PROJECT / RUN_NAME).exists():
        raise SystemExit(
            "Training output folder already exists. "
            "Existing results will not be overwritten."
        )

    verify_dataset()

    print("\nStarting 17-class training...", flush=True)

    model = YOLO("yolov8n-cls.pt")

    model.train(
        data=str(DATASET),
        epochs=20,
        imgsz=224,
        batch=4,
        device="cpu",
        workers=0,
        amp=False,
        cache=False,
        plots=False,
        patience=10,
        seed=42,
        project=str(PROJECT),
        name=RUN_NAME,
        exist_ok=False,
    )

    print("\nTraining completed!", flush=True)
    print(
        "Model:",
        PROJECT / RUN_NAME / "weights" / "best.pt"
    )
