import fitz  # PyMuPDF
from PIL import Image
import io
import os

pdf_path = "/Users/yusun/workspace/tools/photo-picker/11212.pdf"
output_dir = "/Users/yusun/workspace/tools/photo-picker/final_photos"

os.makedirs(output_dir, exist_ok=True)

# Column boundaries (x coordinates) at 3x zoom
col_bounds = [
    (229, 484),   # Col 1
    (537, 792),   # Col 2
    (846, 1101),  # Col 3
    (1154, 1409), # Col 4
    (1463, 1718), # Col 5
    (1771, 2026), # Col 6
    (2080, 2332), # Col 7
]

# Row boundaries (y coordinates) at 3x zoom
# Based on analysis: top margin 55px, each row ~271px tall, gaps ~80px
row_bounds = [
    (55, 326),    # Row 1
    (406, 677),   # Row 2
    (757, 1028),  # Row 3
    (1108, 1379), # Row 4
    (1459, 1730), # Row 5
]

# Photo names by page, in order: row by row from top to bottom, column by column from left to right
photo_names = {
    0: [  # Page 1 (0-indexed)
        # Row 1 (top)
        "DSC_1551_3WBFQ", "DSC_1556_3WBFV", "DSC_3217_3VN5Z", "DSC_3220_3VK0Z", "DSC_3222_3VN64", "DSC_3225_3VK17", "DSC_3819_3VPL6",
        # Row 2
        "DSC_1550_3WBFP", "DSC_1555_3WBFU", "DSC_3217_3VK0W", "DSC_3219_3VN61", "DSC_3222_3VK12", "DSC_3224_3VN66", "DSC_3818_3VPL3",
        # Row 3
        "DSC_1549_3WBFN", "DSC_1554_3WBFT", "DSC_1559_3WBFY", "DSC_3219_3VK0Y", "DSC_3221_3VN63", "DSC_3224_3VK15", "DSC_3226_3VN68",
        # Row 4
        "DSC_1548_3WBFM", "DSC_1553_3WBFS", "DSC_1558_3WBFX", "DSC_3218_3VN60", "DSC_3221_3VK11", "DSC_3223_3VN65", "DSC_3226_3VK19",
        # Row 5 (bottom)
        "DSC_1547_3WBFL", "DSC_1552_3WBFR", "DSC_1557_3WBFW", "DSC_3218_3VK0X", "DSC_3220_3VN62", "DSC_3223_3VK13", "DSC_3225_3VN67",
    ],
    1: [  # Page 2
        "DSC_3824_3VPLQ", "DSC_3829_3VPM0", "DSC_3834_3VPMD", "DSC_3840_3VKSU", "DSC_4746_3W8R9", "DSC_4751_3W8RO", "DSC_4762_3UG17",
        "DSC_3823_3VPLO", "DSC_3828_3VPLY", "DSC_3833_3VPMA", "DSC_3839_3VKSS", "DSC_4745_3W8R7", "DSC_4750_3W8RN", "DSC_4761_3UG16",
        "DSC_3822_3VPLH", "DSC_3827_3VPLV", "DSC_3832_3VPM9", "DSC_3838_3VKSR", "DSC_4744_3W8R5", "DSC_4749_3W8RM", "DSC_4760_3UG15",
        "DSC_3821_3VPLB", "DSC_3826_3VPLT", "DSC_3831_3VPM8", "DSC_3837_3VKSP", "DSC_3842_3VKSW", "DSC_4748_3W8RK", "DSC_4753_3W8RR",
        "DSC_3820_3VPL8", "DSC_3825_3VPLR", "DSC_3830_3VPM5", "DSC_3836_3VKSO", "DSC_3841_3VKSV", "DSC_4747_3W8RJ", "DSC_4752_3W8RQ",
    ],
    2: [  # Page 3
        "DSC_5200_3V4YH", "DSC_5202_3VC53", "DSC_5205_3V4YN", "DSC_5207_3VC58", "DSC_5210_3V4YS", "DSC_5212_3VC5D", "DSC_5215_3V4YX",
        "DSC_5199_3VC50", "DSC_5202_3V4YK", "DSC_5204_3VC55", "DSC_5207_3V4YP", "DSC_5209_3VC5A", "DSC_5212_3V4YU", "DSC_5214_3VC5F",
        "DSC_5199_3V4YG", "DSC_5201_3VC52", "DSC_5204_3V4YM", "DSC_5206_3VC57", "DSC_5209_3V4YR", "DSC_5211_3VC5C", "DSC_5214_3V4YW",
        "DSC_5198_3VC4Z", "DSC_5201_3V4YJ", "DSC_5203_3VC54", "DSC_5206_3V4YO", "DSC_5208_3VC59", "DSC_5211_3V4YT", "DSC_5213_3VC5E",
        "DSC_5198_3V4YF", "DSC_5200_3VC51", "DSC_5203_3V4YL", "DSC_5205_3VC56", "DSC_5208_3V4YQ", "DSC_5210_3VC5B", "DSC_5213_3V4YV",
    ],
    3: [  # Page 4
        "DSC_5217_3VC5I", "DSC_7681_3USZ7", "DSC_7683_3USZK", "DSC_7686_3USZR", "DSC_7688_3UT02", "DSC_7691_3UT0A", "DSC_7693_3UT0K",
        "DSC_5217_3V4YZ", "DSC_5219_3VC5K", "DSC_7683_3USZH", "DSC_7685_3USZQ", "DSC_7688_3USZZ", "DSC_7690_3UT09", "DSC_7693_3UT0I",
        "DSC_5216_3VC5H", "DSC_5219_3V4Z1", "DSC_7682_3USZG", "DSC_7685_3USZO", "DSC_7687_3USZY", "DSC_7690_3UT07", "DSC_7692_3UT0H",
        "DSC_5216_3V4YY", "DSC_5218_3VC5J", "DSC_7682_3USZD", "DSC_7684_3USZN", "DSC_7687_3USZW", "DSC_7689_3UT06", "DSC_7692_3UT0E",
        "DSC_5215_3VC5G", "DSC_5218_3V4Z0", "DSC_7681_3USZC", "DSC_7684_3USZL", "DSC_7686_3USZU", "DSC_7689_3UT03", "DSC_7691_3UT0D",
    ],
    4: [  # Page 5
        "DSC_7696_3UT0U", "DSC_7698_3UT18", "DSC_7859_3USPJ", "DSC_7864_3USPQ", "DSC_7869_3USPZ", "DSC_7874_3USQ8", "DSC_7880_3USQI",
        "DSC_7695_3UT0T", "DSC_7698_3UT14", "DSC_7700_3UT1E", "DSC_7863_3USPP", "DSC_7868_3USPY", "DSC_7873_3USQ7", "DSC_7879_3USQH",
        "DSC_7695_3UT0Q", "DSC_7697_3UT13", "DSC_7700_3UT1C", "DSC_7862_3USPO", "DSC_7867_3USPV", "DSC_7872_3USQ5", "DSC_7878_3USQE",
        "DSC_7694_3UT0P", "DSC_7697_3UT0X", "DSC_7699_3UT1B", "DSC_7861_3USPL", "DSC_7866_3USPU", "DSC_7871_3USQ3", "DSC_7876_3USQA",
        "DSC_7694_3UT0M", "DSC_7696_3UT0W", "DSC_7699_3UT19", "DSC_7860_3USPK", "DSC_7865_3USPR", "DSC_7870_3USQ2", "DSC_7875_3USQ9",
    ],
    5: [  # Page 6
        "DSC_7885_3USQT", "DSC_8812_3VBHJ", "DSC_8817_3VBHO", "DSC_8883_3UR6N", "DSC_8888_3UR6U", "DSC_9980_3UYDN", "DSC_9985_3UYDU",
        "DSC_7884_3USQS", "DSC_8811_3VBHI", "DSC_8816_3VBHN", "DSC_8881_3UR6L", "DSC_8887_3UR6T", "DSC_9979_3UYDM", "DSC_9984_3UYDS",
        "DSC_7883_3USQP", "DSC_8810_3VBHH", "DSC_8815_3VBHM", "DSC_8880_3UR6K", "DSC_8886_3UR6R", "DSC_8891_3UR6X", "DSC_9983_3UYDR",
        "DSC_7882_3USQM", "DSC_7887_3USQV", "DSC_8814_3VBHL", "DSC_8819_3VBHQ", "DSC_8885_3UR6Q", "DSC_8890_3UR6W", "DSC_9982_3UYDQ",
        "DSC_7881_3USQL", "DSC_7886_3USQU", "DSC_8813_3VBHK", "DSC_8818_3VBHP", "DSC_8884_3UR6O", "DSC_8889_3UR6V", "DSC_9981_3UYDP",
    ],
    6: [  # Page 7 (partial page - only 11 photos)
        "DSC_9990_3UYE0", "DSC_1545_3WBFI", None, None, None, None, None,
        "DSC_9989_3UYDZ", "DSC_9994_3UYE6", None, None, None, None, None,
        "DSC_9988_3UYDX", "DSC_9993_3UYE4", None, None, None, None, None,
        "DSC_9987_3UYDW", "DSC_9992_3UYE3", None, None, None, None, None,
        "DSC_9986_3UYDV", "DSC_9991_3UYE1", "DSC_1546_3WBFK", None, None, None, None,
    ],
}

doc = fitz.open(pdf_path)
zoom = 3

photo_index = 0
for page_num in range(len(doc)):
    page = doc[page_num]

    # Render at high resolution
    mat = fitz.Matrix(zoom, zoom)
    pix = page.get_pixmap(matrix=mat)
    img_data = pix.tobytes("png")
    page_img = Image.open(io.BytesIO(img_data))

    print(f"\nPage {page_num + 1}: {page_img.size}")

    names = photo_names.get(page_num, [])
    name_idx = 0

    for row_idx, (y1, y2) in enumerate(row_bounds):
        for col_idx, (x1, x2) in enumerate(col_bounds):
            if name_idx >= len(names):
                break

            name = names[name_idx]
            name_idx += 1

            if name is None:
                continue

            # Crop the photo cell
            photo = page_img.crop((x1, y1, x2, y2))

            # Save
            photo_index += 1
            output_path = os.path.join(output_dir, f"{photo_index:03d}_{name}.png")
            photo.save(output_path)
            print(f"  {photo_index:03d}_{name}.png - size: {photo.size}")

doc.close()
print(f"\n\nDone! Extracted {photo_index} photos to {output_dir}")
