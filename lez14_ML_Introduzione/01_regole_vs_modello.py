from pathlib import Path
import pandas as pd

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
X = df_appartamenti["metri_quadri"]

# Y -> Target
Y = df_appartamenti["prezzo"]