"""
Nén ảnh album cưới.

Cách dùng:
  1. Cài thư viện (chỉ cần làm 1 lần):   pip install pillow
  2. Tạo thư mục "anh-goc" cạnh file này, chép ảnh gốc vào, đặt tên 1.jpg, 2.jpg, 3.jpg...
  3. Chạy:                               python nen_anh.py
  4. Kết quả:
       assets/N.jpg         ảnh lớn đã nén  (cạnh dài 1800px) -> hiện khi bấm vào xem
       assets/thumbs/N.jpg  ảnh nhỏ         (cạnh dài 700px)  -> hiện trong lưới album
  5. Đẩy thư mục assets lên GitHub. KHÔNG đẩy thư mục anh-goc (ảnh gốc nặng).
"""
from pathlib import Path
from PIL import Image, ImageOps

SRC = Path("anh-goc")
BIG = Path("assets")
THUMB = Path("assets/thumbs")
BIG_SIZE, BIG_QUALITY = 1800, 82
THUMB_SIZE, THUMB_QUALITY = 700, 75
EXTS = {".jpg", ".jpeg", ".png", ".webp"}


def save(img, size, quality, path):
    out = img.copy()
    out.thumbnail((size, size), Image.LANCZOS)  # chỉ thu nhỏ, giữ tỉ lệ
    # progressive: khi mạng chậm ảnh hiện mờ rồi nét dần, thay vì từng dải
    out.save(path, "JPEG", quality=quality, optimize=True, progressive=True)


def main():
    if not SRC.is_dir():
        raise SystemExit('Chưa có thư mục "anh-goc". Hãy tạo và chép ảnh gốc vào.')
    BIG.mkdir(exist_ok=True)
    THUMB.mkdir(parents=True, exist_ok=True)
    files = sorted(p for p in SRC.iterdir() if p.suffix.lower() in EXTS)
    if not files:
        raise SystemExit('Thư mục "anh-goc" đang trống.')
    for p in files:
        img = ImageOps.exif_transpose(Image.open(p))  # sửa ảnh bị xoay do chụp bằng điện thoại
        img = img.convert("RGB")
        name = p.stem + ".jpg"
        save(img, BIG_SIZE, BIG_QUALITY, BIG / name)
        save(img, THUMB_SIZE, THUMB_QUALITY, THUMB / name)
        print(f"{p.name}: {p.stat().st_size//1024} KB -> "
              f"{(BIG/name).stat().st_size//1024} KB (lớn), {(THUMB/name).stat().st_size//1024} KB (nhỏ)")
    print("Xong.")


if __name__ == "__main__":
    main()
