from PIL import Image
import struct
from pathlib import Path

def convert_map(png_path, bin_path):
    with Image.open(png_path) as image:
        image = image.convert("RGB")
        width, height = image.size
        pixels = image.load()

        coordinates = []

        for y in range(height):
            for x in range(width):
                r, g, b = pixels[x, y]

                if r < 128 and g < 128 and b < 128:
                    coordinates.append((x, y))

    score = coordinates[::20]

    with open(bin_path, "wb") as f:
        f.write(struct.pack("<IIII", width, height, len(coordinates), len(score)))

        for x, y in coordinates:
            f.write(struct.pack("<II", x, y))

        for x, y in score:
            f.write(struct.pack("<II", x, y))


def main():
    script_dir = Path(__file__).resolve().parent
    input_dir = script_dir / "testes_png"
    output_dir = script_dir / "testes_bin"

    output_dir.mkdir(exist_ok=True)

    png_files = sorted(input_dir.glob("*.png"))

    for png_path in png_files:
        bin_path = output_dir / f"{png_path.stem}.bin"
        convert_map(png_path, bin_path)


if __name__ == "__main__":
    main()