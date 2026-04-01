import pandas as pd

df = pd.DataFrame({
    "user_id": [1, 1, 1, 1, 2, 2, 2, 2],
    "date":    ["2024-01-01", "2024-01-02", "2024-01-03", "2024-01-04",
                "2024-01-01", "2024-01-02", "2024-01-03", "2024-01-04"],
    "sales":   [100, 200, 300, 400, 50, 150, 250, 350]
})

# Beklenen:
# user_id=1, 2024-01-03 → (100+200+300) / 3 = 200.0
# user_id=1, 2024-01-04 → (200+300+400) / 3 = 300.0

# Sabit ortalama    → transform("mean")
# Kayan ortalama    → transform(lambda x: x.rolling(window=3).mean())
# Kümülatif toplam  → transform(lambda x: x.cumsum())
# Kayan max         → transform(lambda x: x.rolling(window=3).max())

df.groupby("user_id")["sales"].transform(lambda x: x.rolling(window=3).mean())

import numpy as np
a = np.array([1, 2, 3, 4, 5], dtype=np.float64)

b=a
b *=2
b

df = pd.DataFrame({
    "stock":  ["AAPL", "AAPL", "AAPL", "AAPL", "AAPL",
               "GOOG", "GOOG", "GOOG", "GOOG", "GOOG"],
    "price":  [150, 152, 148, 155, 160,
               2800, 2820, 2790, 2850, 2900]
})

df["rolling_5day_avg"] = df.groupby("stock")["price"].transform(lambda x: x.rolling(window=5).mean())

def multiply(x, factor=2):
    return x * factor

functions = []
for factor in [1, 2, 3]:
    functions.append(lambda x: multiply(x, factor))

results = [f(10) for f in functions]
print(results)