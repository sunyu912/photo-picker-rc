import fitz  # PyMuPDF
from PIL import Image
import io
import os

pdf_path = "/Users/yusun/workspace/tools/photo-picker/11212.pdf"
output_dir = "/Users/yusun/workspace/tools/photo-picker/extracted_photos"

os.makedirs(output_dir, exist_ok=True)

# Photo names from the PDF (in order of appearance on each page, row by row from bottom to top, left to right)
photo_names_by_page = [
    # Page 1 - 35 photos (7 rows x 5 cols, but some variation)
    [
        # Row 1 (bottom)
        "DSC_1547_3WBFL", "DSC_1552_3WBFR", "DSC_1557_3WBFW", "DSC_3218_3VK0X", "DSC_3220_3VN62", "DSC_3223_3VK13", "DSC_3225_3VN67",
        # Row 2
        "DSC_1548_3WBFM", "DSC_1553_3WBFS", "DSC_1558_3WBFX", "DSC_3218_3VN60", "DSC_3221_3VK11", "DSC_3223_3VN65", "DSC_3226_3VK19",
        # Row 3
        "DSC_1549_3WBFN", "DSC_1554_3WBFT", "DSC_1559_3WBFY", "DSC_3219_3VK0Y", "DSC_3221_3VN63", "DSC_3224_3VK15", "DSC_3226_3VN68",
        # Row 4
        "DSC_1550_3WBFP", "DSC_1555_3WBFU", "DSC_3217_3VK0W", "DSC_3219_3VN61", "DSC_3222_3VK12", "DSC_3224_3VN66", "DSC_3818_3VPL3",
        # Row 5 (top)
        "DSC_1551_3WBFQ", "DSC_1556_3WBFV", "DSC_3217_3VN5Z", "DSC_3220_3VK0Z", "DSC_3222_3VN64", "DSC_3225_3VK17", "DSC_3819_3VPL6",
    ],
    # Page 2 - 35 photos
    [
        "DSC_3820_3VPL8", "DSC_3825_3VPLR", "DSC_3830_3VPM5", "DSC_3836_3VKSO", "DSC_3841_3VKSV", "DSC_4747_3W8RJ", "DSC_4752_3W8RQ",
        "DSC_3821_3VPLB", "DSC_3826_3VPLT", "DSC_3831_3VPM8", "DSC_3837_3VKSP", "DSC_3842_3VKSW", "DSC_4748_3W8RK", "DSC_4753_3W8RR",
        "DSC_3822_3VPLH", "DSC_3827_3VPLV", "DSC_3832_3VPM9", "DSC_3838_3VKSR", "DSC_4744_3W8R5", "DSC_4749_3W8RM", "DSC_4760_3UG15",
        "DSC_3823_3VPLO", "DSC_3828_3VPLY", "DSC_3833_3VPMA", "DSC_3839_3VKSS", "DSC_4745_3W8R7", "DSC_4750_3W8RN", "DSC_4761_3UG16",
        "DSC_3824_3VPLQ", "DSC_3829_3VPM0", "DSC_3834_3VPMD", "DSC_3840_3VKSU", "DSC_4746_3W8R9", "DSC_4751_3W8RO", "DSC_4762_3UG17",
    ],
    # Page 3 - 35 photos
    [
        "DSC_5198_3V4YF", "DSC_5200_3VC51", "DSC_5203_3V4YL", "DSC_5205_3VC56", "DSC_5208_3V4YQ", "DSC_5210_3VC5B", "DSC_5213_3V4YV",
        "DSC_5198_3VC4Z", "DSC_5201_3V4YJ", "DSC_5203_3VC54", "DSC_5206_3V4YO", "DSC_5208_3VC59", "DSC_5211_3V4YT", "DSC_5213_3VC5E",
        "DSC_5199_3V4YG", "DSC_5201_3VC52", "DSC_5204_3V4YM", "DSC_5206_3VC57", "DSC_5209_3V4YR", "DSC_5211_3VC5C", "DSC_5214_3V4YW",
        "DSC_5199_3VC50", "DSC_5202_3V4YK", "DSC_5204_3VC55", "DSC_5207_3V4YP", "DSC_5209_3VC5A", "DSC_5212_3V4YU", "DSC_5214_3VC5F",
        "DSC_5200_3V4YH", "DSC_5202_3VC53", "DSC_5205_3V4YN", "DSC_5207_3VC58", "DSC_5210_3V4YS", "DSC_5212_3VC5D", "DSC_5215_3V4YX",
    ],
    # Page 4 - 35 photos
    [
        "DSC_5215_3VC5G", "DSC_5218_3V4Z0", "DSC_7681_3USZC", "DSC_7684_3USZL", "DSC_7686_3USZU", "DSC_7689_3UT03", "DSC_7691_3UT0D",
        "DSC_5216_3V4YY", "DSC_5218_3VC5J", "DSC_7682_3USZD", "DSC_7684_3USZN", "DSC_7687_3USZW", "DSC_7689_3UT06", "DSC_7692_3UT0E",
        "DSC_5216_3VC5H", "DSC_5219_3V4Z1", "DSC_7682_3USZG", "DSC_7685_3USZO", "DSC_7687_3USZY", "DSC_7690_3UT07", "DSC_7692_3UT0H",
        "DSC_5217_3V4YZ", "DSC_5219_3VC5K", "DSC_7683_3USZH", "DSC_7685_3USZQ", "DSC_7688_3USZZ", "DSC_7690_3UT09", "DSC_7693_3UT0I",
        "DSC_5217_3VC5I", "DSC_7681_3USZ7", "DSC_7683_3USZK", "DSC_7686_3USZR", "DSC_7688_3UT02", "DSC_7691_3UT0A", "DSC_7693_3UT0K",
    ],
    # Page 5 - 35 photos
    [
        "DSC_7694_3UT0M", "DSC_7696_3UT0W", "DSC_7699_3UT19", "DSC_7860_3USPK", "DSC_7865_3USPR", "DSC_7870_3USQ2", "DSC_7875_3USQ9",
        "DSC_7694_3UT0P", "DSC_7697_3UT0X", "DSC_7699_3UT1B", "DSC_7861_3USPL", "DSC_7866_3USPU", "DSC_7871_3USQ3", "DSC_7876_3USQA",
        "DSC_7695_3UT0Q", "DSC_7697_3UT13", "DSC_7700_3UT1C", "DSC_7862_3USPO", "DSC_7867_3USPV", "DSC_7872_3USQ5", "DSC_7878_3USQE",
        "DSC_7695_3UT0T", "DSC_7698_3UT14", "DSC_7700_3UT1E", "DSC_7863_3USPP", "DSC_7868_3USPY", "DSC_7873_3USQ7", "DSC_7879_3USQH",
        "DSC_7696_3UT0U", "DSC_7698_3UT18", "DSC_7859_3USPJ", "DSC_7864_3USPQ", "DSC_7869_3USPZ", "DSC_7874_3USQ8", "DSC_7880_3USQI",
    ],
    # Page 6 - 35 photos
    [
        "DSC_7881_3USQL", "DSC_7886_3USQU", "DSC_8813_3VBHK", "DSC_8818_3VBHP", "DSC_8884_3UR6O", "DSC_8889_3UR6V", "DSC_9982_3UYDQ",
        "DSC_7882_3USQM", "DSC_7887_3USQV", "DSC_8814_3VBHL", "DSC_8819_3VBHQ", "DSC_8885_3UR6Q", "DSC_8890_3UR6W", "DSC_9983_3UYDR",
        "DSC_7883_3USQP", "DSC_8810_3VBHH", "DSC_8815_3VBHM", "DSC_8880_3UR6K", "DSC_8886_3UR6R", "DSC_8891_3UR6X", "DSC_9984_3UYDS",
        "DSC_7884_3USQS", "DSC_8811_3VBHI", "DSC_8816_3VBHN", "DSC_8881_3UR6L", "DSC_8887_3UR6T", "DSC_9979_3UYDM", "DSC_9985_3UYDU",
        "DSC_7885_3USQT", "DSC_8812_3VBHJ", "DSC_8817_3VBHO", "DSC_8883_3UR6N", "DSC_8888_3UR6U", "DSC_9980_3UYDN", "DSC_9981_3UYDP",
    ],
    # Page 7 - 11 photos (partial page)
    [
        "DSC_9986_3UYDV", "DSC_9991_3UYE1", "DSC_1546_3WBFK",
        "DSC_9987_3UYDW", "DSC_9992_3UYE3",
        "DSC_9988_3UYDX", "DSC_9993_3UYE4",
        "DSC_9989_3UYDZ", "DSC_9994_3UYE6",
        "DSC_9990_3UYE0", "DSC_1545_3WBFI",
    ],
]

doc = fitz.open(pdf_path)

# Render each page at high resolution and detect/crop photos
for page_num in range(len(doc)):
    page = doc[page_num]

    # Render at higher resolution for better quality
    zoom = 3  # 3x zoom for better quality
    mat = fitz.Matrix(zoom, zoom)
    pix = page.get_pixmap(matrix=mat)

    # Convert to PIL Image
    img_data = pix.tobytes("png")
    page_img = Image.open(io.BytesIO(img_data))

    print(f"Page {page_num + 1}: {page_img.size}")

    # Save full page for inspection
    page_img.save(os.path.join(output_dir, f"page_{page_num + 1}_full.png"))

doc.close()
print("Done! Check the page images to determine photo grid positions.")
