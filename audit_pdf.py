import pymupdf, os

pdf_path = 'e:/ecoroute-vadodara/EcoRoute_Vadodara_Major_Project_Report.pdf'
doc = pymupdf.open(pdf_path)
print(f"Total Pages in PDF: {len(doc)}")

preview_dir = 'e:/ecoroute-vadodara/report_assets/pdf_previews'
os.makedirs(preview_dir, exist_ok=True)

for i in range(len(doc)):
    page = doc[i]
    text = page.get_text().strip()
    images = page.get_images()
    first_line = text.splitlines()[0] if text.splitlines() else "EMPTY"
    last_line = text.splitlines()[-1] if text.splitlines() else "EMPTY"
    print(f"Page {i+1:2d}: chars={len(text):4d}, images={len(images)}, title='{first_line[:40]}', footer='{last_line[:35]}'")
    
    # Save preview image for key pages
    if i+1 in [1, 5, 8, 13, 17, 23, 25, 26, 27, 29, 31]:
        pix = page.get_pixmap(dpi=150)
        pix.save(os.path.join(preview_dir, f"page_{i+1:02d}.png"))

print(f"\nPDF Audited Successfully. Key page previews saved to {preview_dir}")
