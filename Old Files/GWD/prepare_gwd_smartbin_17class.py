from pathlib import Path
import os

ROOT = Path(__file__).resolve().parent
DEST = ROOT / "GWD_smartbin_17class"

CLASSES = {
    "Beverage_Can": ["Metal/beverage_cans"],
    "Beverage_Carton": ["Paper_Cardboard/tetra_pak", "Paper_Cardboard/carton"],
    "Plastic_Bottle": ["Plastics/plastic_bottle"],

    "electrical_cables": ["Electronic/electrical_cables"],
    "electronic_chips": ["Electronic/electronic_chips"],
    "electronic_components": ["Electronic/electronic_components"],
    "laptops": ["Electronic/laptops"],
    "small_appliances": ["Electronic/small_appliances"],
    "smartphones": ["Electronic/smartphones"],

    "bandai": ["Medical_Hazardous/bandai"],
    "diaper": ["Medical_Hazardous/diaper"],
    "gloves": ["Medical_Hazardous/gloves"],
    "masks": ["Medical_Hazardous/masks"],
    "medicine_and_strip": ["Medical_Hazardous/medicine_and_strip"],
    "pesticide_bottle": ["Medical_Hazardous/pesticide_bottle"],
    "syringe": ["Medical_Hazardous/syringe"],
    "thermometer": ["Medical_Hazardous/thermometer"],
}

EXPECTED = {
    "train": {
        "Beverage_Can": 1144,
        "Beverage_Carton": 936,
        "Plastic_Bottle": 595,
        "electrical_cables": 377,
        "electronic_chips": 361,
        "electronic_components": 1035,
        "laptops": 317,
        "small_appliances": 592,
        "smartphones": 174,
        "bandai": 319,
        "diaper": 602,
        "gloves": 280,
        "masks": 319,
        "medicine_and_strip": 1032,
        "pesticide_bottle": 687,
        "syringe": 322,
        "thermometer": 555,
    },
    "val": {
        "Beverage_Can": 143,
        "Beverage_Carton": 116,
        "Plastic_Bottle": 74,
        "electrical_cables": 47,
        "electronic_chips": 45,
        "electronic_components": 129,
        "laptops": 39,
        "small_appliances": 74,
        "smartphones": 21,
        "bandai": 40,
        "diaper": 75,
        "gloves": 35,
        "masks": 40,
        "medicine_and_strip": 129,
        "pesticide_bottle": 85,
        "syringe": 40,
        "thermometer": 69,
    },
    "test": {
        "Beverage_Can": 143,
        "Beverage_Carton": 115,
        "Plastic_Bottle": 76,
        "electrical_cables": 48,
        "electronic_chips": 46,
        "electronic_components": 130,
        "laptops": 41,
        "small_appliances": 74,
        "smartphones": 23,
        "bandai": 40,
        "diaper": 76,
        "gloves": 36,
        "masks": 39,
        "medicine_and_strip": 129,
        "pesticide_bottle": 87,
        "syringe": 41,
        "thermometer": 70,
    }
}

EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}

if DEST.exists():
    raise SystemExit(f"Destination already exists: {DEST}")

plan = []
total_expected = 0

for split in ("train", "val", "test"):
    for label, source_folders in CLASSES.items():
        selected = []

        for source_class in source_folders:
            folder = ROOT / split / source_class
            if not folder.is_dir():
                raise SystemExit(f"Missing folder: {folder}")

            source_tag = source_class.split("/")[-1]

            for image in sorted(folder.iterdir()):
                if image.is_file() and image.suffix.lower() in EXTENSIONS:
                    target = DEST / split / label / f"{source_tag}__{image.name}"
                    selected.append((image, target))

        expected_count = EXPECTED[split][label]
        total_expected += expected_count

        if len(selected) != expected_count:
            raise SystemExit(
                f"Count mismatch for {split}/{label}: got {len(selected)}, expected {expected_count}"
            )

        names = [t.name.lower() for _, t in selected]
        if len(names) != len(set(names)):
            raise SystemExit(f"Filename collision in {split}/{label}")

        plan.extend(selected)

if len(plan) != total_expected:
    raise SystemExit(f"Unexpected total image count: {len(plan)} vs expected {total_expected}")

for source, target in plan:
    target.parent.mkdir(parents=True, exist_ok=True)
    os.link(source, target)

print("\n=== GWD SMARTBIN 17-CLASS DATASET CREATED ===")
for split in ("train", "val", "test"):
    print(f"\n{split.upper()}:")
    split_total = 0
    for label in CLASSES:
        folder = DEST / split / label
        count = len(list(folder.iterdir()))
        split_total += count
        print(f"  {label}: {count}")
    print(f"  TOTAL: {split_total}")

print(f"\nGrand total: {len(plan)}")
print(f"Location: {DEST}")
print("Original GWD files were not modified.")
