import pandas as pd
from pathlib import Path

DATI = Path(__file__).parent / "dati"

clienti = pd.read_csv(DATI / "clienti.csv")
ordini = pd.read_csv(DATI / "ordini.csv", encoding="cp1252", sep=";", decimal=",")

# # STEP 0 - Verifica e statistiche

# print(clienti.head(3))
# print(ordini.head(3))
n_clienti_iniziali = len(clienti)
n_ordini_iniziali = len(ordini)
print(f"Clienti letti: {n_clienti_iniziali}")
print(f"Ordini letti: {n_ordini_iniziali}")

# Verifica dei dati mancanti
# print(clienti.isna().sum())
# print(ordini.isna().sum())

# STEP 1 - Rimozione dei duplicati
clienti = clienti.drop_duplicates();
ordini = ordini.drop_duplicates();

print(f"Clienti senza duplicati: {len(clienti)} - Duplicati: {n_clienti_iniziali - len(clienti)}")
print(f"Ordini senza duplicati: {len(ordini)} - Duplicati: {n_ordini_iniziali - len(ordini)}")