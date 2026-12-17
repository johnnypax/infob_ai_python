from pathlib import Path
import pandas as pd

from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.dummy import DummyRegressor

DATI = Path(__file__).parent / "dati" / "case.csv"
df = pd.read_csv(DATI)

# Features
X = df.drop(columns="prezzo")    # Tutto tranne il prezzo

# Target
y = df["prezzo"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Baseline del modello
baseline = DummyRegressor(strategy="mean")
baseline.fit(X_train, y_train)

modello = LinearRegression()
modello.fit(X_train, y_train)

# R2 -> Quanto sono meglio di chi risponde sempre con la stessa media (baseline)
r2_baseline = r2_score(y_test, baseline.predict(X_test))
r2_modello = r2_score(y_test, modello.predict(X_test))

print("R2 baseline:", r2_baseline)
print("R2 modello:", r2_modello)

# metri_quadri,stanze,piano,eta_casa_anni,distanza_centro_km
X_prova = pd.DataFrame( [{
    "metri_quadri": 152,
    "stanze": 4,
    "piano": 1,
    "eta_casa_anni": 69,
    "distanza_centro_km": 15
}] )
print("Valore previsto:", modello.predict(X_prova)[0]) # Attendibilità del 90%