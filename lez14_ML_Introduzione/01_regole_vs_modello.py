from pathlib import Path
import pandas as pd
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt
import numpy as np

DATI_APPARTAMENTI = Path(__file__).parent / "dati" / "appartamenti.csv"
df_appartamenti = pd.read_csv(DATI_APPARTAMENTI)

print(df_appartamenti.head(3))

media_mq = df_appartamenti["metri_quadri"].mean()
print(f"Media metri quadri: {media_mq}")

media_prezzi = df_appartamenti["prezzo"].mean()
print(f"Media prezzi: {media_prezzi}")

media_prezzo_mq = media_prezzi / media_mq
print(f"Prezzo al metro quadro: {media_prezzo_mq}")

# APPROCCIO CLASSICO (sbagliato)
def regola_agente_immobiliare(mq):
    return media_prezzo_mq * mq

print("Valore della casa di 100mq: ", regola_agente_immobiliare(100))

# MACHINE LEARNING
# X -> Features
X = df_appartamenti[["metri_quadri"]]

# Y -> Target
y = df_appartamenti[["prezzo"]]

# Dichiarazione del modello vuoto
modello = LinearRegression()

# Addestramento
modello.fit(X, y)

# Nuovo valore predetto
nuovo = pd.DataFrame( {"metri_quadri": [100]} )
predizione_prezzo = modello.predict(nuovo)

print("-"*30)

print(f"Previsione per 100mq con modello: {predizione_prezzo[0]}")

# Grafica

plt.scatter(df_appartamenti["metri_quadri"], df_appartamenti["prezzo"])

asse_mq = np.linspace(40, 150, 100) # Creo 100 punti da 40 a 150 (dim. del grafico)
plt.plot(asse_mq, regola_agente_immobiliare(asse_mq), "--", color="green", label="Regola fatta a mano")
plt.plot(asse_mq, modello.predict( pd.DataFrame( {"metri_quadri": asse_mq} ) ), label="Regola imparata")

plt.legend()
plt.xlabel("Metri quadri")
plt.ylabel("Prezzi in Euro")

plt.show()

print("-"*30)
