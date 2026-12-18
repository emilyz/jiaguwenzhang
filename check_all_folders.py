import os

image_exts = (".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff")

# 1. Inspect the 0-image anomaly folder: 1374_1375
anomaly_path = "HUST-OBC/deciphered/1374_1375"
print("=== Inspecting HUST-OBC/deciphered/1374_1375 ===")
if os.path.exists(anomaly_path):
    contents = os.listdir(anomaly_path)
    print(f"Found {len(contents)} item(s): {contents[:10]}")
else:
    print("Folder not found.")

print("\n=== Full HUST-OBC Dataset Summary ===")
for sub in ["deciphered", "undeciphered", "GuoXueDaShi_1390"]:
    sub_path = os.path.join("HUST-OBC", sub)
    if not os.path.isdir(sub_path):
        continue
    classes = 0
    total_imgs = 0
    for root, dirs, files in os.walk(sub_path):
        imgs = [f for f in files if f.lower().endswith(image_exts)]
        if imgs:
            classes += 1
            total_imgs += len(imgs)
    print(f"{sub:18s} -> {classes:5d} non-empty folders | {total_imgs:6d} images")
