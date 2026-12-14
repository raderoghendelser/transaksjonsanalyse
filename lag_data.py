import random
import pandas as pd

random.seed(42)

# Byer med omtrentlig vekt (høyere vekt = flere transaksjoner)
byer = {
    "Oslo": 30, "Bergen": 12, "Trondheim": 10, "Stavanger": 9,
    "Kristiansand": 5, "Drammen": 5, "Tromsø": 5, "Fredrikstad": 4,
    "Bodø": 3, "Ålesund": 3,
}

# Vekt per time i døgnet (0-23): lavt om natten, topper ved lunsj og ettermiddag
time_vekt = [1, 1, 1, 1, 1, 2, 4, 8, 10, 10, 12, 15,
             18, 15, 12, 12, 16, 20, 18, 14, 10, 6, 3, 2]

datoer = pd.date_range("2026-01-01", "2026-03-31").tolist()

rader = []
for i in range(50000):
    rader.append({
        "transaksjon_id": i + 1,
        "by": random.choices(list(byer), weights=list(byer.values()))[0],
        "dato": random.choice(datoer).date(),
        "time": random.choices(range(24), weights=time_vekt)[0],
        "belop_nok": round(random.lognormvariate(5.0, 0.8), 2),
    })

df = pd.DataFrame(rader)
df.to_csv("transaksjoner.csv", index=False)

print("Antall transaksjoner per by:")
print(df.groupby("by").size().sort_values(ascending=False))

print("\nAntall transaksjoner per time:")
print(df.groupby("time").size())

print("\nHvilken time er travlest i hver by:")
print(df.groupby(["by", "time"]).size().groupby("by").idxmax())