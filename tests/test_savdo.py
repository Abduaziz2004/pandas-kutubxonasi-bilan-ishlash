import sys
from pathlib import Path

import pandas as pd

sys.path.append(str(Path(__file__).parents[1]))
from savdo import oqish, tozalash


def test_tozalash_kichik_jadval():
    df = pd.DataFrame({
        "id": [1, 1, 2, 3], "shahar": [" FARG'ONA ", " FARG'ONA ", "Toshkent", "Samarqand"],
        "soni": [2.0, 2.0, None, 4.0], "narx": [5000, 5000, 14000, 100],
    })
    toza = tozalash(df)
    assert toza["id"].tolist() == [1, 3]
    assert toza["shahar"].tolist() == ["Farg'ona", "Samarqand"]
    assert toza["summa"].tolist() == [10000, 400]


def test_haqiqiy_fayl():
    toza = tozalash(oqish())
    assert toza["id"].is_unique
    assert not toza.isna().any().any()
    assert set(toza["shahar"]) == {"Farg'ona", "Toshkent", "Samarqand"}
