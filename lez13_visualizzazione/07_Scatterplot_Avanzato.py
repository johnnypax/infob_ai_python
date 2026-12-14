import pandas as pd
import seaborn as sn
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "ore_studio": [1, 2, 3, 4, 5, 6, 7, 8, 9],
    "voto": [17, 19, 18, 22, 24, 23, 27, 29, 28],
    "modalita": [
        "Online", "Presenza", "Online",
        "Presenza", "Online", "Presenza",
        "Online", "Presenza", "Online"
    ]
})

print(df)
