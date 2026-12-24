"""2-dars. Bo'sh qiymat, takror qator va har xil yozilgan nomlar."""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
from savdo import oqish, tozalash

df = oqish()
print("Bo'sh qiymatlar:\n", df.isna().sum())
print("\nTakror id lar:", df.duplicated(subset="id").sum())
print("\nShahar nomlari (tozalashdan oldin):", sorted(df["shahar"].unique()))

toza = tozalash(df)
print("\nShahar nomlari (keyin):", sorted(toza["shahar"].unique()))
print(f"Qatorlar: {len(df)} -> {len(toza)}")
