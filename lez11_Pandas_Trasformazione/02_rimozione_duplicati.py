import pandas as pd

data = {
    'Nome': [   'Anna',     'Luca',     'Luca', 'MaRco'],
    'Età': [    23,         30,         30,     -15]
}

df = pd.DataFrame(data)
# print(df)

print("+"*50)

# Rimozione duplicati
df_sd = df.drop_duplicates()
print(df_sd)

print("+"*50)

df_sd = df_sd.rename(columns={"Età": "Anni"})
df_sd["Nome"] = df_sd["Nome"].str.upper()

df_sd = df_sd.sort_values(by="Anni", ascending=False)
# print(df_sd)

df_filtro = df_sd[(df_sd["Anni"] > 0)]
print(df_filtro)