import pandas as pd
from pathlib import Path

# Percorso della cartella dati
CARTELLA_DATI = Path(__file__).parent / "dati_task"
FILE_EXCEL = CARTELLA_DATI / "negozio_sport.xlsx"

# 1. Elenco dei fogli di Excel
excel = pd.ExcelFile(FILE_EXCEL)

print("Fogli presenti:")
print(excel.sheet_names)

# 2. Lettura dei fogli sotto forma di dictionary { "Ordini": ..., "Clienti": ...}
fogli = pd.read_excel(FILE_EXCEL, sheet_name=None)
# print(fogli)

ordini = fogli["Ordini"]
prodotti = fogli["Prodotti"]
clienti = fogli["Clienti"]

# 3. Esplorazione del DF

# print(prodotti.head(5))

# print(prodotti.info())

# print(prodotti.describe())

# Unione di tabelle

vendite = pd.merge(
    ordini,
    prodotti,
    on="id_prodotto",
    how="inner",
    validate="many_to_one"
)

vendite = pd.merge(
    vendite,
    clienti,
    on="id_cliente",
    how="inner",
    validate="many_to_one"
)

print("Dataframe vendite totali:")
# print(vendite.head(5))

vendite["totale"] = vendite["prezzo_listino"] * vendite["quantita"]

vendite["totale_finale"] = vendite["totale"]

vendite.loc[ vendite["tessera_fedelta"] == "Sì", "totale_finale" ] = vendite["totale"] * 0.9

# print( vendite["data_ordine"].dtype )
vendite["mese"] = vendite["data_ordine"].dt.month
print(vendite.head(5))

