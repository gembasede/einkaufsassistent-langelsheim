import pymupdf
import os
import datetime

today = datetime.date.today()
if today.weekday() >= 5:
    target_monday = today + datetime.timedelta(days=(7 - today.weekday()))
else:
    target_monday = today - datetime.timedelta(days=today.weekday())
kw = target_monday.isocalendar()[1]
year = target_monday.year

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pdf_dir = os.path.join(project_root, "Prospekte", str(year), f"KW_{kw}")
img_out_dir = os.path.join(pdf_dir, "images")
os.makedirs(img_out_dir, exist_ok=True)

crops = [
    # ALDI NORD
    {
        "id": "aldi_rinderhack_xxl",
        "pdf": "ALDI_Nord.pdf",
        "page": 1,
        "bbox": [0.05, 0.41, 0.34, 0.59],
        "name": "Rinderhackfleisch XXL 800g (ALDI)"
    },
    {
        "id": "aldi_gouda_xxl",
        "pdf": "ALDI_Nord.pdf",
        "page": 1,
        "bbox": [0.36, 0.36, 0.65, 0.57],
        "name": "MILSANI Gouda XXL 600g (ALDI)"
    },
    {
        "id": "aldi_kartoffeln",
        "pdf": "ALDI_Nord.pdf",
        "page": 2,
        "bbox": [0.03, 0.65, 0.49, 0.95],
        "name": "Speisekartoffeln La Vie 1,5kg (ALDI)"
    },
    {
        "id": "aldi_putengeschnetzeltes",
        "pdf": "ALDI_Nord.pdf",
        "page": 4,
        "bbox": [0.03, 0.32, 0.34, 0.53],
        "name": "Puten-Geschnetzeltes 350g (ALDI)"
    },

    # PENNY
    {
        "id": "penny_kaergarden",
        "pdf": "PENNY.pdf",
        "page": 1,
        "bbox": [0.03, 0.41, 0.34, 0.64],
        "name": "Arla Kærgården (PENNY)"
    },
    {
        "id": "penny_laetta",
        "pdf": "PENNY.pdf",
        "page": 1,
        "bbox": [0.34, 0.64, 0.65, 0.95],
        "name": "Lätta Halbfettmargarine (PENNY)"
    },
    {
        "id": "penny_paprika_mix",
        "pdf": "PENNY.pdf",
        "page": 4,
        "bbox": [0.10, 0.16, 0.88, 0.35],
        "name": "Paprika-Mix XXL 1kg (PENNY)"
    },
    {
        "id": "penny_bio_tomaten",
        "pdf": "PENNY.pdf",
        "page": 4,
        "bbox": [0.03, 0.36, 0.48, 0.68],
        "name": "Naturgut Bio-Cherry-Romatomaten (PENNY)"
    },

    # NETTO MARKEN-DISCOUNT
    {
        "id": "netto_kerrygold",
        "pdf": "Netto_Marken_Discount.pdf",
        "page": 1,
        "bbox": [0.36, 0.27, 0.58, 0.57],
        "name": "Kerrygold Irische Butter (Netto)"
    },
    {
        "id": "netto_schweinenacken",
        "pdf": "Netto_Marken_Discount.pdf",
        "page": 1,
        "bbox": [0.02, 0.58, 0.36, 0.78],
        "name": "Schweine-Nacken ohne Knochen (Netto)"
    },
    {
        "id": "netto_bio_bananen",
        "pdf": "Netto_Marken_Discount.pdf",
        "page": 1,
        "bbox": [0.01, 0.19, 0.36, 0.57],
        "name": "BioBio Bio Bananen (Netto)"
    },
    {
        "id": "netto_fischstaebchen",
        "pdf": "Netto_Marken_Discount.pdf",
        "page": 2,
        "bbox": [0.66, 0.26, 0.98, 0.49],
        "name": "Iglo 15 Fischstäbchen (Netto)"
    },
    {
        "id": "netto_hackfleisch",
        "pdf": "Netto_Marken_Discount.pdf",
        "page": 6,
        "bbox": [0.03, 0.27, 0.66, 0.48],
        "name": "Gut Ponholz Hackfleisch gemischt (Netto)"
    },

    # REWE
    {
        "id": "rewe_buko",
        "pdf": "REWE.pdf",
        "page": 1,
        "bbox": [0.34, 0.78, 0.66, 0.97],
        "name": "Arla Buko Frischkäse (REWE)"
    },
    {
        "id": "rewe_haribo",
        "pdf": "REWE.pdf",
        "page": 1,
        "bbox": [0.66, 0.32, 0.98, 0.52],
        "name": "Haribo Goldbären / Crazy Crunchies (REWE)"
    },
    {
        "id": "rewe_weihenstephan_butter",
        "pdf": "REWE.pdf",
        "page": 5,
        "bbox": [0.74, 0.50, 0.99, 0.74],
        "name": "Weihenstephan Butter (REWE)"
    }
]

print(f"Schneide {len(crops)} Produktbilder für KW {kw} ({year}) zu...")

for c in crops:
    pdf_path = os.path.join(pdf_dir, c["pdf"])
    if not os.path.exists(pdf_path):
        print(f"PDF nicht gefunden: {pdf_path}")
        continue
    doc = pymupdf.open(pdf_path)
    page = doc[c["page"] - 1]

    rect = page.rect
    w, h = rect.width, rect.height

    x0, y0, x1, y1 = c["bbox"]
    crop_rect = pymupdf.Rect(x0 * w, y0 * h, x1 * w, y1 * h)

    pix = page.get_pixmap(clip=crop_rect, dpi=200)
    out_file = os.path.join(img_out_dir, f"{c['id']}.jpg")
    pix.save(out_file)
    doc.close()
    print(f"Cropped {c['name']} -> {out_file} ({pix.width}x{pix.height})")

print(f"\nAlle Produktbilder erfolgreich zugeschnitten in:\n{img_out_dir}")
