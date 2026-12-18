import os
import pandas as pd

base_dir = "HUST-OBC/deciphered"
image_exts = (".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff")

rows = []

for char_label in sorted(os.listdir(base_dir)):
    folder_path = os.path.join(base_dir, char_label)
    if not os.path.isdir(folder_path):
        continue
    images = [f for f in os.listdir(folder_path) if f.lower().endswith(image_exts)]
    rows.append({
        "character": char_label,
        "image_count": len(images)
    })

df = pd.DataFrame(rows).sort_values(by="image_count", ascending=False).reset_index(drop=True)

output_csv = "hust_obc_inventory.csv"
df.to_csv(output_csv, index=False)

print(f"Total deciphered character classes: {len(df)}")
print(f"Total deciphered character images:  {df['image_count'].sum()}")
print(f"Saved full inventory to: {output_csv}\n")
print("Top 10 most frequent character classes:")
print(df.head(10).to_string(index=False))
