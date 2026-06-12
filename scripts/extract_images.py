#!/usr/bin/env python3
"""Извлечение изображений из исходного PDF в assets/images/."""

import shutil
from pathlib import Path

import fitz

ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "Презентация ска.docx.pdf"
EXTRACTED = ROOT / "extracted" / "pdf_images"
ASSETS = ROOT / "assets" / "images"

MAPPING = {
    "slide1-arena": ["page06_img02_1280x960.jpeg"],
    "slide2-portfolio": [
        "page06_img02_1280x960.jpeg",
        "page09_img01_1200x747.jpeg",
        "page12_img02_1280x719.jpeg",
        "page16_img02_2047x921.jpeg",
    ],
    "project1-ice-arena": [
        "page03_img01_1535x2047.jpeg",
        "page03_img02_2047x1535.jpeg",
        "page04_img01_1535x2047.jpeg",
        "page04_img02_2047x1535.jpeg",
        "page05_img01_2047x1535.jpeg",
        "page05_img02_1535x2047.jpeg",
        "page06_img01_2047x1535.jpeg",
        "page06_img02_1280x960.jpeg",
    ],
    "project2-hockey-city": [
        "page07_img01_2047x1535.jpeg",
        "page07_img02_2047x1535.jpeg",
        "page08_img01_2047x1535.jpeg",
        "page08_img02_2047x1535.jpeg",
        "page09_img01_1200x747.jpeg",
        "page09_img02_1280x854.jpeg",
    ],
    "project3-fok": [
        "page10_img01_922x614.jpeg",
        "page10_img02_1600x1059.jpeg",
        "page11_img01_1600x1059.jpeg",
        "page11_img02_1280x719.jpeg",
        "page12_img01_1280x719.jpeg",
        "page12_img02_1280x719.jpeg",
    ],
    "project4-manege": [
        "page13_img01_1600x1200.jpeg",
        "page13_img02_2048x1536.jpeg",
        "page14_img01_800x600.jpeg",
        "page14_img02_1280x960.jpeg",
        "page15_img01_1280x960.jpeg",
        "page16_img02_2047x921.jpeg",
    ],
    "project5-zenit": [
        "page17_img01_2048x1536.jpeg",
        "page17_img02_2048x1536.jpeg",
        "page18_img01_800x600.jpeg",
        "page18_img02_800x600.jpeg",
        "page19_img01_796x465.jpeg",
        "page19_img02_1024x653.jpeg",
    ],
}


def extract_raw() -> int:
    EXTRACTED.mkdir(parents=True, exist_ok=True)
    doc = fitz.open(PDF)
    count = 0
    for page_num in range(doc.page_count):
        page = doc[page_num]
        for img_index, img in enumerate(page.get_images(full=True)):
            xref = img[0]
            base = doc.extract_image(xref)
            ext = base["ext"]
            w, h = base["width"], base["height"]
            fname = EXTRACTED / f"page{page_num + 1:02d}_img{img_index + 1:02d}_{w}x{h}.{ext}"
            fname.write_bytes(base["image"])
            count += 1
    doc.close()
    return count


def organize() -> None:
    for folder, files in MAPPING.items():
        target = ASSETS / folder
        target.mkdir(parents=True, exist_ok=True)
        for old in target.glob("*"):
            old.unlink()
        for idx, fname in enumerate(files, 1):
            src = EXTRACTED / fname
            dst = target / f"{idx:02d}{src.suffix}"
            shutil.copy2(src, dst)


if __name__ == "__main__":
    n = extract_raw()
    organize()
    print(f"Извлечено {n} изображений -> {ASSETS}")
