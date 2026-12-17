from pathlib import Path
import pandas as pd

from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.dummy import DummyClassifier

DATI = Path(__file__).parent / "dati" / "studenti.csv"
df = pd.read_csv(DATI)

# Features
X = df.drop(columns="promosso")

# Target
y = df["promosso"]

print("Studenti promossi", y.value_counts().to_dict())

# Insiemi di Train e Test:
# stratify=y mantiene la stessa proporzione (75% promossi) sia nel train sia nel test.
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

baseline = DummyClassifier(strategy="most_frequent")
baseline.fit(X_train, y_train)

modello = LogisticRegression(max_iter=1000)
modello.fit(X_train, y_train)

# ACCURACY = percentuale di previsioni corrette (Alta è meglio!)
# accuracy = 0.92 (92%) -> Azzeccato 92 studenti su 100
acc_baseline = accuracy_score(y_test, baseline.predict(X_test))
acc_modello = accuracy_score(y_test, modello.predict(X_test))

print("Baseline accuracy (promosso) = ", acc_baseline)
print("Baseline modello (promosso) = ", acc_modello)

X_prova = pd.DataFrame( [{
    "ore_studio_settimana": 12,
    "lezioni_seguite": 1,
    "esercizi_consegnati": 0,
}] )
print("Valore previsto:", modello.predict(X_prova)[0]) # Attendibilità del 90%