import matplotlib.pyplot as plt
import pandas as pd

sorgente = {
    'Città': ['Pratola Peligna', 'Milano', 'Torino'],
    'Popolazione': [3689, 9856, 8556]
}

df = pd.DataFrame(sorgente)
print(df)

# Grafico

plt.bar(df["Città"], df["Popolazione"])
plt.title("Popolazione per città (migliaia)")
plt.xlabel("Città")
plt.ylabel("Numero persone")

plt.show()