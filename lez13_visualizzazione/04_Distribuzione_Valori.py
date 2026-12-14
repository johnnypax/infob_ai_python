import matplotlib.pyplot as plt
import seaborn as sns

eta = [23, 35, 29, 40, 50, 41, 23, 29, 36, 41, 40, 41]

# KDE (Kernel density estimation) come ricadono maggiormente in frequenza i nostri dati

# Fonte dei dati
# plt.hist(eta, bins=4, color="green", edgecolor="black")
sns.histplot(eta, kde=True)

# Labels
plt.title("Distribuzione in frequenza \ndelle età nelle classi di Giovanni")
plt.xlabel("Età")
plt.ylabel("Frequenza")
# plt.grid(True)

# Visualizzazione
plt.show()
