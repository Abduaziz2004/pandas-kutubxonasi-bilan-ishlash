"""Darslarda ishlatiladigan umumiy funksiyalar."""
from pathlib import Path

import pandas as pd

FAYL = Path(__file__).parent / "data" / "savdo.csv"


def oqish(yol=FAYL) -> pd.DataFrame:
    return pd.read_csv(yol, parse_dates=["sana"])


def tozalash(df: pd.DataFrame) -> pd.DataFrame:
    """Takrorlarni va soni noma'lum qatorlarni olib tashlaydi, shahar nomini tartibga soladi."""
    toza = df.drop_duplicates(subset="id").dropna(subset=["soni"]).copy()
    # str.title() "Farg'Ona" qilib qo'yadi, shuning uchun capitalize
    toza["shahar"] = toza["shahar"].str.strip().str.capitalize()
    toza["soni"] = toza["soni"].astype(int)
    toza["summa"] = toza["soni"] * toza["narx"]
    return toza.reset_index(drop=True)
