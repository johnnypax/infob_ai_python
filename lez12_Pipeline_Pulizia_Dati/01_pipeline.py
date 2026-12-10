import pandas as pd
from pathlib import Path

DATI = Path(__file__).parent / "dati"
PULITI = DATI / "puliti"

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

print("-"*50)

# print(ordini.head(10))
# print(ordini["prezzo_unitario"].dtype) # str quando non ha un valore, inserisce "nan"
# print(ordini["prezzo_unitario"].isna().sum())

prezzi = ordini["prezzo_unitario"].astype("string") 
# print(prezzi.dtype) # Se non c'è un valore -> inserisce pd.NA
# print(prezzi.isna().sum())

prezzi = prezzi.str.replace("€", "", regex=False)   # 1.889,99_€ -> 1.889,99_
prezzi = prezzi.str.strip()                         # 1.889,99_ -> 1.889,99
prezzi = prezzi.str.replace(".", "", regex=False)   # 1.889,99 -> 1889,99
prezzi = prezzi.str.replace(",", ".", regex=False)  # 1889,99 -> 1889.99

ordini["prezzo_unitario"] = pd.to_numeric(prezzi, errors="coerce")
# ordini["prezzo_unitario"] = ordini["prezzo_unitario"].fillna(ordini["prezzo_unitario"].mean())
# ordini = ordini.dropna()

# Operazioni sulle date

testo_date = ordini["data_ordine"]
date = pd.to_datetime(testo_date, format="%Y-%m-%d", errors="coerce")

date_italiane = pd.to_datetime(testo_date, format="%d/%m/%Y", errors="coerce")
date = date.fillna(date_italiane)

date_con_ora = pd.to_datetime(testo_date, format="%Y-%m-%d %H:%M", errors="coerce")
date = date.fillna(date_con_ora)

ordini["data_ordine"] = date

# print(ordini["data_ordine"].isna().sum())

# Normalizzazione dei canali

ordini["canale"] = ordini["canale"].str.strip().str.upper()

# STEP 2 - Scarti

ordini["motivo_scarto"] = ""

ordini.loc[ ordini["quantita"] <= 0, "motivo_scarto"] = "quantita non positiva"
ordini.loc[ ordini["prezzo_unitario"].isna(), "motivo_scarto"] = "prezzo non valido"
ordini.loc[ ordini["data_ordine"].isna(), "motivo_scarto"] = "data non valida"

scarti = ordini[ ordini["motivo_scarto"] != "" ].copy()
ordini = ordini[ ordini["motivo_scarto"] == "" ].copy()

print(f"Ordini senza scarti: {len(ordini)}")
print(f"Scarti: {len(scarti)}")

ordini = ordini.drop(columns="motivo_scarto")
# print(ordini.head(5))

PULITI.mkdir(exist_ok=True)

ordini.to_csv(PULITI / "ordini_puliti.csv", index=False)
scarti.to_csv(PULITI / "ordini_scarti.csv", index=True)
print("Programma terminato")