"""3-dars. groupby, pivot_table va oylar bo'yicha hisob."""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
from savdo import oqish, tozalash

df = tozalash(oqish())

print("Mahsulotlar bo'yicha:\n", df.groupby("mahsulot").agg(
    savdolar=("id", "count"), jami_soni=("soni", "sum"), tushum=("summa", "sum"),
).sort_values("tushum", ascending=False))

print("\nShahar va mahsulot kesimida tushum:\n", df.pivot_table(
    index="shahar", columns="mahsulot", values="summa", aggfunc="sum", fill_value=0))

oylik = df.groupby(df["sana"].dt.to_period("M"))["summa"].sum()
print("\nOylik tushum:\n", oylik)
print("\nO'tgan oyga nisbatan o'zgarish, %:\n", (oylik.pct_change() * 100).round(1))
