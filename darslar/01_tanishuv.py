"""1-dars. Faylni o'qish va jadval bilan tanishish."""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
from savdo import oqish

df = oqish()

print("O'lchami (qator, ustun):", df.shape)
print("\nBirinchi 5 qator:\n", df.head())
print("\nUstun turlari:\n", df.dtypes)
print("\nSonli ustunlar statistikasi:\n", df[["soni", "narx"]].describe().round(1))

# Bitta ustun — Series, bir nechta ustun — DataFrame
print("\nMahsulotlar:", df["mahsulot"].unique())

# Shart bo'yicha tanlash: har bir shart qavsda, "va" uchun &
katta = df[(df["mahsulot"] == "Guruch") & (df["soni"] > 15)]
print("\n15 tadan ko'p guruch olinganlar:\n", katta[["sana", "shahar", "soni"]].head())
