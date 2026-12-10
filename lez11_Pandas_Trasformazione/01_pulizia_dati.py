import numpy as np
import pandas as pd

data = {
    'Nome':     ['Anna',    'Luca',         'Marco',    'Giulia'],
    'Età':      [23,        np.nan,         35,         29],
    'Città':    ['Roma',    'Milano',       None,       'Torino']
}

df = pd.DataFrame(data)
print(df)

# Verifica di nullability o NaN
# print(df.isnull())
# print(df.isna())

print("+"*50)

# Rimuovere le righe con NaN
# df_senza_nan = df.dropna()
# print(df_senza_nan)

df["Città"] = df["Città"].fillna("Sconosciuta")

df["Età"] = df["Età"].fillna(df["Età"].mean())
print(df)