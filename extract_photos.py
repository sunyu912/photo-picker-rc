import fitz  # PyMuPDF
import os
import re

pdf_path = "/Users/yusun/workspace/tools/photo-picker/11212.pdf"
output_dir = "/Users/yusun/workspace/tools/photo-picker/photos"

os.makedirs(output_dir, exist_ok=True)

doc = fitz.open(pdf_path)

image_count = 0
for page_num in range(len(doc)):
    page = doc[page_num]
    image_list = page.get_images()

    print(f"Page {page_num + 1}: Found {len(image_list)} images")

    for img_index, img in enumerate(image_list):
        xref = img[0]
        base_image = doc.extract_image(xref)
        image_bytes = base_image["image"]
        image_ext = base_image["ext"]

        # Save with sequential naming
        image_count += 1
        image_filename = f"photo_{image_count:03d}.{image_ext}"
        image_path = os.path.join(output_dir, image_filename)

        with open(image_path, "wb") as f:
            f.write(image_bytes)

doc.close()
print(f"\nTotal images extracted: {image_count}")
