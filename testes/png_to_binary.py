from PIL import Image
from skimage.morphology import skeletonize
import numpy as np
import struct
from pathlib import Path


def convert_map(png_path, bin_path):
    with Image.open(png_path) as image:
        image = image.convert("RGB")
        width, height = image.size
        pixels = np.array(image)

    coordinates = [
        (x, y)
        for y in range(height)
        for x in range(width)
        if all(pixels[y, x] < 128)
    ]

    skeleton = skeletonize(
        np.all(pixels < 128, axis=2)
    )

    points = {
        (x, y)
        for y, x in np.argwhere(skeleton)
    }

    def neighbours(p):
        x, y = p
        return [
            (x + dx, y + dy)
            for dx in (-1, 0, 1)
            for dy in (-1, 0, 1)
            if (dx or dy) and (x + dx, y + dy) in points
        ]

    endpoints = [p for p in points if len(neighbours(p)) == 1]

    start = min(
        endpoints or list(points),
        key=lambda p: p[0]**2 + p[1]**2
    )

    ordered = [start]
    visited = {start}
    current = start

    while True:
        candidates = [
            p for p in neighbours(current)
            if p not in visited
        ]

        if not candidates:
            break

        current = candidates[0]
        ordered.append(current)
        visited.add(current)

    score = ordered[::20]

    with open(bin_path, "wb") as f:
        f.write(struct.pack(
            "<IIII", width, height, len(coordinates), len(score)
        ))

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