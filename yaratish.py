"""O'quv uchun sun'iy savdo ma'lumotini yaratadi: data/savdo.csv

Ataylab xatolar qo'shilgan (bo'sh qiymat, takror qator, har xil yozuv),
chunki 2-darsda ularni tozalashni o'rganamiz.
"""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

MAHSULOTLAR = {"Non": 5000, "Sut": 14000, "Guruch": 22000, "Choy": 18000, "Shakar": 13000}
SHAHARLAR = ["Farg'ona", "Toshkent", "Samarqand"]


def main() -> None:
    r = random.Random(42)
    qatorlar = []
    for i in range(1, 301):
        mahsulot = r.choice(list(MAHSULOTLAR))
        shahar = r.choice(SHAHARLAR)
        soni = r.randint(1, 20)
        if r.random() < 0.05:
            soni = ""
        if r.random() < 0.08:
            shahar = f" {shahar.upper()} "
        sana = date(2026, 1, 1) + timedelta(days=r.randrange(181))
        qatorlar.append([i, sana.isoformat(), shahar, mahsulot, soni, MAHSULOTLAR[mahsulot]])
    qatorlar += r.sample(qatorlar, 6)

    yol = Path(__file__).parent / "data" / "savdo.csv"
    with yol.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["id", "sana", "shahar", "mahsulot", "soni", "narx"])
        w.writerows(qatorlar)


if __name__ == "__main__":
    main()
