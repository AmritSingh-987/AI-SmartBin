from pathlib import Path
from ultralytics import YOLO

ROOT = Path(__file__).resolve().parent
DATASET = ROOT / "MMoRWaD_classification_5class"

if __name__ == "__main__":
    for split in ("train", "val", "test"):
        if not (DATASET / split).is_dir():
            raise SystemExit(f"Missing dataset folder: {split}")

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
        fraction=1.0,
        plots=False,
        patience=10,
        seed=42,
        project=str(ROOT / "runs" / "classify"),
        name="mmorwad_5class_v1",
        exist_ok=False
    )

    print("\nMMoRWaD training completed!")
