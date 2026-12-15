"""Compare full-page source and exported slide PNGs. Requires Pillow."""
import argparse
from pathlib import Path
from PIL import Image, ImageChops, ImageOps

def read(path):
    with Image.open(path) as src:
        pic = src.convert("RGBA")
        bg = Image.new("RGB", pic.size, "white")
        bg.paste(pic, mask=pic.getchannel("A"))
        return bg

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("render", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    a, b = read(args.source), read(args.render)
    if abs(a.width - b.width) > 1 or abs(a.height - b.height) > 1:
        parser.error(f"Page sizes differ {a.size} vs {b.size}. Check canvas and render at equal DPI.")
    if a.size == b.size:
        print("Identical RGB pixels on white at this size." if ImageChops.difference(a,b).getbbox() is None
              else "Pixel differences detected. Inspect the overlay.")
    else:
        print("Different dimensions. Padding only for inspection.")
    size = max(a.width,b.width), max(a.height,b.height)
    a, b = [p if p.size == size
            else ImageOps.expand(p, (0,0,size[0]-p.width,size[1]-p.height), "white") for p in (a,b)]
    left, right = a.convert("L"), b.convert("L")
    overlay = Image.merge("RGB", (right, left, left))
    diff = ImageChops.difference(a,b).point(lambda x: min(255, x*3))
    sheet = Image.new("RGB", (size[0]*2,size[1]*2), "white")
    for i, image in enumerate((a,b,overlay,diff)):
        sheet.paste(image, (size[0]*(i%2),size[1]*(i//2)))
    with args.output.open("xb") as stream:
        sheet.save(stream, format="PNG")
    print("Top: original | exported. Bottom: source red, export cyan | amplified RGB difference.")
    print("Inspect each region, including small text. This comparison cannot certify editability.")

if __name__ == "__main__":
    main()
