import pandas as pd

df = pd.read_csv("hust_obc_inventory.csv")

print("=== HUST-OBC Deciphered Class Distribution ===")
print(f"Total classes:  {len(df)}")
print(f"Total images:   {df['image_count'].sum()}")
print(f"Mean per class: {df['image_count'].mean():.1f}")
print(f"Median:         {df['image_count'].median():.1f}")
print(f"Max (ID {df.iloc[0]['character']}): {df['image_count'].max()}")
print(f"Min (ID {df.iloc[-1]['character']}): {df['image_count'].min()}")
print(f"\nClasses with < 10 images: {(df['image_count'] < 10).sum()} ({(df['image_count'] < 10).mean()*100:.1f}%)")
print(f"Classes with >= 50 images: {(df['image_count'] >= 50).sum()} ({(df['image_count'] >= 50).mean()*100:.1f}%)")
print(f"Classes with >= 100 images: {(df['image_count'] >= 100).sum()} ({(df['image_count'] >= 100).mean()*100:.1f}%)")
