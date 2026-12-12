from pathlib import Path
from PIL import Image, ImageDraw, ImageOps
import random

root = Path(__file__).resolve().parent

classes = [
    "Metal/beverage_cans",
    "Metal/metal_containers",
    "Paper_Cardboard/tetra_pak",
    "Paper_Cardboard/carton",
    "Paper_Cardboard/cardboard",
    "Plastics/plastic_bottle",
    "Plastics/other_bottle",
    "Plastics/plastic_container",
    "Glass/glass",
    "Glass/brown_glass",
]

columns = 4
cell_width = 240
row_height = 190

sheet = Image.new(
    "RGB",
    (columns * cell_width, len(classes) * row_height),
    "white"
)

draw = ImageDraw.Draw(sheet)

for row, category in enumerate(classes):
    folder = root / "train" / category

    files = sorted(
        p for p in folder.iterdir()
        if p.is_file()
        and p.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp")
    )

    selected = random.Random(42 + row).sample(
        files, min(columns, len(files))
    )

    y = row * row_height

    draw.text((10, y + 4), category, fill="black")

    for col, path in enumerate(selected):
        with Image.open(path) as original:
            img = ImageOps.exif_transpose(original)
            img = img.convert("RGB")
            img.thumbnail((225, 145))

            x = col * cell_width + (cell_width - img.width) // 2

            sheet.paste(img, (x, y + 30))

    print(f"{category}: {len(files)} images")

output = root / "gwd_class_preview.jpg"
sheet.save(output, quality=90)

print("\nPreview created:", output)
