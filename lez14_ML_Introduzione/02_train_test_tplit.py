from pathlib import Path
import pandas as pd

from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

DATI = Path(__file__).parent / "dati" / "case.csv"
df = pd.read_csv(DATI)

# Features
X = df.drop(columns="prezzo")    # Tutto tranne il prezzo

# Target
y = df["prezzo"]

# print(X.head(3))
# print(y.head(3))

# -------------------------> Valutazione
def valuta(nome, prezzi_veri, prezzi_previsti):
    print("Valutazione di: ", nome)

    # MAE (Mean Absolute Error, errore assoluto medio)
    #   = di quanti euro sbaglia il modello, in media, su ogni casa.
    #   Esempio: MAE = 15.000  ->  "in media sbaglio il prezzo di 15.000 euro".
    #   Più è BASSO, meglio è. È la metrica più facile da spiegare a un cliente.
    #
    mae = mean_absolute_error(prezzi_veri, prezzi_previsti)
    print("MAE: ", mae)

    # RMSE (Root Mean Squared Error, radice dell'errore quadratico medio)
    #   = come il MAE, sempre in euro, ma gli errori GRANDI pesano di più.
    #   Se l'RMSE è molto più alto del MAE, il modello ogni tanto fa errori grossi.
    #   Più è BASSO, meglio è.
    #
    rmse = mean_squared_error(prezzi_veri, prezzi_previsti) ** 0.5
    print("RMSE: ", rmse)

    # R² (R quadro, si legge "erre due")
    #   = quanto il modello è migliore di chi risponde SEMPRE con il prezzo medio.
    #   R² = 1     -> previsioni perfette
    #   R² = 0.8   -> il modello spiega l'80% delle differenze di prezzo tra le case
    #   R² = 0     -> come rispondere sempre con la media: il modello non serve
    #   R² < 0     -> peggio della media: il modello sta sbagliando qualcosa
    #   Più è ALTO, meglio è. Non ha unità di misura: utile per confrontare modelli.
    # 
    r2 = r2_score(prezzi_veri, prezzi_previsti)
    print("R2: ", r2)

# DecisionTreeRegressor è un albero di domande. Senza limiti

# # METODO SBAGLIATO: Stesso training, Stesso Test
# albero_decisione = DecisionTreeRegressor(random_state=42) # 42 lo rende deterministico
# albero_decisione.fit(X, y)
# # VALUTARE
# #                            Stesso training   Stesso test
# valuta("Albero senza limiti", y,               albero_decisione.predict(X))

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print("Casi di train:", len(X_train), "Casi di test:", len(X_test))

albero_decisione = DecisionTreeRegressor(random_state=42)
albero_decisione.fit(X_train, y_train)

# print("Voto dato al train")               # Verifica, deve essere (errore = 0)
# valuta("Albero senza limiti", y_train, albero_decisione.predict(X_train))

print("Voto dato al test")
valuta("Albero senza limiti", y_test, albero_decisione.predict(X_test))

print("+"*30)

albero_decisione_tre = DecisionTreeRegressor(max_depth=3, random_state=42)
albero_decisione_tre.fit(X_train, y_train)

valuta("Albero a tre livelli", y_test, albero_decisione_tre.predict(X_test))

print("+"*30)

lineare = LinearRegression()
lineare.fit(X_train, y_train)

valuta("Regressore lineare", y_test, lineare.predict(X_test))

