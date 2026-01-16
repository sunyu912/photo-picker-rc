import fitz  # PyMuPDF
from PIL import Image
import io
import os

pdf_path = "/Users/yusun/workspace/tools/photo-picker/11212.pdf"
output_dir = "/Users/yusun/workspace/tools/photo-picker/cropped_photos"

os.makedirs(output_dir, exist_ok=True)

# All photo names in the order they appear in the PDF (reading left to right, top to bottom for each page)
all_photos = []

# Page 1 - reading from the PDF image: top row first, left to right
page1 = [
    # Top row (row 1)
    "DSC_1551_3WBFQ", "DSC_1556_3WBFV", "DSC_3217_3VN5Z", "DSC_3220_3VK0Z", "DSC_3222_3VN64", "DSC_3225_3VK17", "DSC_3819_3VPL6",
    # Row 2
    "DSC_1550_3WBFP", "DSC_1555_3WBFU", "DSC_3217_3VK0W", "DSC_3219_3VN61", "DSC_3222_3VK12", "DSC_3224_3VN66", "DSC_3818_3VPL3",
    # Row 3
    "DSC_1549_3WBFN", "DSC_1554_3WBFT", "DSC_1559_3WBFY", "DSC_3219_3VK0Y", "DSC_3221_3VN63", "DSC_3224_3VK15", "DSC_3226_3VN68",
    # Row 4
    "DSC_1548_3WBFM", "DSC_1553_3WBFS", "DSC_1558_3WBFX", "DSC_3218_3VN60", "DSC_3221_3VK11", "DSC_3223_3VN65", "DSC_3226_3VK19",
    # Row 5 (bottom)
    "DSC_1547_3WBFL", "DSC_1552_3WBFR", "DSC_1557_3WBFW", "DSC_3218_3VK0X", "DSC_3220_3VN62", "DSC_3223_3VK13", "DSC_3225_3VN67",
]
all_photos.extend(page1)

# Page 2
page2 = [
    "DSC_3824_3VPLQ", "DSC_3829_3VPM0", "DSC_3834_3VPMD", "DSC_3840_3VKSU", "DSC_4746_3W8R9", "DSC_4751_3W8RO", "DSC_4762_3UG17",
    "DSC_3823_3VPLO", "DSC_3828_3VPLY", "DSC_3833_3VPMA", "DSC_3839_3VKSS", "DSC_4745_3W8R7", "DSC_4750_3W8RN", "DSC_4761_3UG16",
    "DSC_3822_3VPLH", "DSC_3827_3VPLV", "DSC_3832_3VPM9", "DSC_3838_3VKSR", "DSC_4744_3W8R5", "DSC_4749_3W8RM", "DSC_4760_3UG15",
    "DSC_3821_3VPLB", "DSC_3826_3VPLT", "DSC_3831_3VPM8", "DSC_3837_3VKSP", "DSC_3842_3VKSW", "DSC_4748_3W8RK", "DSC_4753_3W8RR",
    "DSC_3820_3VPL8", "DSC_3825_3VPLR", "DSC_3830_3VPM5", "DSC_3836_3VKSO", "DSC_3841_3VKSV", "DSC_4747_3W8RJ", "DSC_4752_3W8RQ",
]
all_photos.extend(page2)

# Page 3
page3 = [
    "DSC_5200_3V4YH", "DSC_5202_3VC53", "DSC_5205_3V4YN", "DSC_5207_3VC58", "DSC_5210_3V4YS", "DSC_5212_3VC5D", "DSC_5215_3V4YX",
    "DSC_5199_3VC50", "DSC_5202_3V4YK", "DSC_5204_3VC55", "DSC_5207_3V4YP", "DSC_5209_3VC5A", "DSC_5212_3V4YU", "DSC_5214_3VC5F",
    "DSC_5199_3V4YG", "DSC_5201_3VC52", "DSC_5204_3V4YM", "DSC_5206_3VC57", "DSC_5209_3V4YR", "DSC_5211_3VC5C", "DSC_5214_3V4YW",
    "DSC_5198_3VC4Z", "DSC_5201_3V4YJ", "DSC_5203_3VC54", "DSC_5206_3V4YO", "DSC_5208_3VC59", "DSC_5211_3V4YT", "DSC_5213_3VC5E",
    "DSC_5198_3V4YF", "DSC_5200_3VC51", "DSC_5203_3V4YL", "DSC_5205_3VC56", "DSC_5208_3V4YQ", "DSC_5210_3VC5B", "DSC_5213_3V4YV",
]
all_photos.extend(page3)

# Page 4
page4 = [
    "DSC_5217_3VC5I", "DSC_7681_3USZ7", "DSC_7683_3USZK", "DSC_7686_3USZR", "DSC_7688_3UT02", "DSC_7691_3UT0A", "DSC_7693_3UT0K",
    "DSC_5217_3V4YZ", "DSC_5219_3VC5K", "DSC_7683_3USZH", "DSC_7685_3USZQ", "DSC_7688_3USZZ", "DSC_7690_3UT09", "DSC_7693_3UT0I",
    "DSC_5216_3VC5H", "DSC_5219_3V4Z1", "DSC_7682_3USZG", "DSC_7685_3USZO", "DSC_7687_3USZY", "DSC_7690_3UT07", "DSC_7692_3UT0H",
    "DSC_5216_3V4YY", "DSC_5218_3VC5J", "DSC_7682_3USZD", "DSC_7684_3USZN", "DSC_7687_3USZW", "DSC_7689_3UT06", "DSC_7692_3UT0E",
    "DSC_5215_3VC5G", "DSC_5218_3V4Z0", "DSC_7681_3USZC", "DSC_7684_3USZL", "DSC_7686_3USZU", "DSC_7689_3UT03", "DSC_7691_3UT0D",
]
all_photos.extend(page4)

# Page 5
page5 = [
    "DSC_7696_3UT0U", "DSC_7698_3UT18", "DSC_7859_3USPJ", "DSC_7864_3USPQ", "DSC_7869_3USPZ", "DSC_7874_3USQ8", "DSC_7880_3USQI",
    "DSC_7695_3UT0T", "DSC_7698_3UT14", "DSC_7700_3UT1E", "DSC_7863_3USPP", "DSC_7868_3USPY", "DSC_7873_3USQ7", "DSC_7879_3USQH",
    "DSC_7695_3UT0Q", "DSC_7697_3UT13", "DSC_7700_3UT1C", "DSC_7862_3USPO", "DSC_7867_3USPV", "DSC_7872_3USQ5", "DSC_7878_3USQE",
    "DSC_7694_3UT0P", "DSC_7697_3UT0X", "DSC_7699_3UT1B", "DSC_7861_3USPL", "DSC_7866_3USPU", "DSC_7871_3USQ3", "DSC_7876_3USQA",
    "DSC_7694_3UT0M", "DSC_7696_3UT0W", "DSC_7699_3UT19", "DSC_7860_3USPK", "DSC_7865_3USPR", "DSC_7870_3USQ2", "DSC_7875_3USQ9",
]
all_photos.extend(page5)

# Page 6
page6 = [
    "DSC_7885_3USQT", "DSC_8812_3VBHJ", "DSC_8817_3VBHO", "DSC_8883_3UR6N", "DSC_8888_3UR6U", "DSC_9980_3UYDN", "DSC_9985_3UYDU",
    "DSC_7884_3USQS", "DSC_8811_3VBHI", "DSC_8816_3VBHN", "DSC_8881_3UR6L", "DSC_8887_3UR6T", "DSC_9979_3UYDM", "DSC_9984_3UYDS",
    "DSC_7883_3USQP", "DSC_8810_3VBHH", "DSC_8815_3VBHM", "DSC_8880_3UR6K", "DSC_8886_3UR6R", "DSC_8891_3UR6X", "DSC_9983_3UYDR",
    "DSC_7882_3USQM", "DSC_7887_3USQV", "DSC_8814_3VBHL", "DSC_8819_3VBHQ", "DSC_8885_3UR6Q", "DSC_8890_3UR6W", "DSC_9982_3UYDQ",
    "DSC_7881_3USQL", "DSC_7886_3USQU", "DSC_8813_3VBHK", "DSC_8818_3VBHP", "DSC_8884_3UR6O", "DSC_8889_3UR6V", "DSC_9981_3UYDP",
]
all_photos.extend(page6)

# Page 7 (partial - only first 2 columns have 5 rows, then 1 photo in 3rd column)
page7 = [
    "DSC_9990_3UYE0", "DSC_1545_3WBFI",
    "DSC_9989_3UYDZ", "DSC_9994_3UYE6",
    "DSC_9988_3UYDX", "DSC_9993_3UYE4",
    "DSC_9987_3UYDW", "DSC_9992_3UYE3",
    "DSC_9986_3UYDV", "DSC_9991_3UYE1", "DSC_1546_3WBFK",
]
all_photos.extend(page7)

print(f"Total photos to extract: {len(all_photos)}")

doc = fitz.open(pdf_path)

# Grid configuration based on page analysis
# Page is 2526x1786 at 3x zoom
# 7 columns, 5 rows
cols = 7
rows = 5
zoom = 3

# Calculate cell dimensions
# These values are approximate and may need adjustment
page_width = 2526
page_height = 1786

# Measured from the rendered image:
# Left margin: ~5px, Right margin: ~5px
# Top margin: ~5px, Bottom margin: ~5px
# Photos appear to be evenly spaced

left_margin = 5
top_margin = 5
right_margin = 5
bottom_margin = 5

usable_width = page_width - left_margin - right_margin
usable_height = page_height - top_margin - bottom_margin

cell_width = usable_width / cols
cell_height = usable_height / rows

print(f"Cell size: {cell_width:.1f} x {cell_height:.1f}")

photo_index = 0
for page_num in range(len(doc)):
    page = doc[page_num]

    # Render at high resolution
    mat = fitz.Matrix(zoom, zoom)
    pix = page.get_pixmap(matrix=mat)
    img_data = pix.tobytes("png")
    page_img = Image.open(io.BytesIO(img_data))

    # Determine how many photos on this page
    if page_num < 6:
        num_photos = 35  # 7 x 5
    else:
        num_photos = 11  # Page 7 has fewer

    print(f"\nPage {page_num + 1}: extracting {num_photos} photos")

    for i in range(num_photos):
        if photo_index >= len(all_photos):
            break

        # Calculate row and column
        row = i // cols
        col = i % cols

        # Calculate crop box
        x1 = int(left_margin + col * cell_width)
        y1 = int(top_margin + row * cell_height)
        x2 = int(x1 + cell_width)
        y2 = int(y1 + cell_height)

        # Crop the photo
        photo = page_img.crop((x1, y1, x2, y2))

        # Save with the correct name
        photo_name = all_photos[photo_index]
        output_path = os.path.join(output_dir, f"{photo_index + 1:03d}_{photo_name}.png")
        photo.save(output_path)
        print(f"  Saved: {photo_index + 1:03d}_{photo_name}.png ({photo.size})")

        photo_index += 1

doc.close()
print(f"\n\nDone! Extracted {photo_index} photos to {output_dir}")
