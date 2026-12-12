from pathlib import Path
from ultralytics import YOLO

ROOT = Path(__file__).resolve().parent

MODEL = ROOT / "runs/classify/mmorwad_5class_v1/weights/best.pt"
DATASET = ROOT / "MMoRWaD_classification_5class"

if __name__ == "__main__":
    if not MODEL.is_file():
        raise SystemExit(f"Model not found: {MODEL}")

    model = YOLO(str(MODEL))

    metrics = model.val(
        data=str(DATASET),
        split="test",
        imgsz=224,
        batch=8,
        device="cpu",
        workers=0,
        plots=True,
        project=str(ROOT / "runs/classify"),
        name="mmorwad_test_v1"
    )

    print("\n=== MMoRWaD FINAL TEST RESULTS ===")
    print(f"Top-1 accuracy: {metrics.top1:.2%}")
    print(f"Top-5 accuracy: {metrics.top5:.2%}")
    print(f"Results saved to: {metrics.save_dir}")
