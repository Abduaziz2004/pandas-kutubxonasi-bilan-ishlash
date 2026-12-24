"""4-dars. Ikki jadvalni merge bilan birlashtirish va natijani saqlash."""
import sys
from pathlib import Path

import pandas as pd

sys.path.append(str(Path(__file__).parents[1]))
from savdo import oqish, tozalash

df = tozalash(oqish())
toifalar = pd.DataFrame({
    "mahsulot": ["Non", "Sut", "Guruch", "Choy"],
    "toifa": ["Yangi", "Yangi", "Quruq", "Ichimlik"],
})

# how="left": savdo yo'qolmaydi. "Shakar" toifalar jadvalida yo'q, shuning uchun NaN bo'ladi
birga = df.merge(toifalar, on="mahsulot", how="left", validate="many_to_one")
print("Toifasi topilmaganlar:", birga.loc[birga["toifa"].isna(), "mahsulot"].unique())

birga["toifa"] = birga["toifa"].fillna("Boshqa")
hisobot = birga.groupby("toifa", as_index=False)["summa"].sum()
print("\nToifalar bo'yicha:\n", hisobot)

natija = Path("hisobot.csv")
hisobot.to_csv(natija, index=False)
print("\nSaqlandi:", natija)
