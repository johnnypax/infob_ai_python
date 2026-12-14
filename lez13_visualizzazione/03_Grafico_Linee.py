import matplotlib.pyplot as plt

mesi = ['Gen', 'Feb', 'Mar', 'Apr']
vendite = [100, 120, 90, 150]
vendite_due = [50, 16, 86, 130]

plt.plot(mesi, vendite, color="green", linestyle=":", marker="s")
plt.plot(mesi, vendite_due, color="blue", linestyle=":", marker="s")

plt.title("Vendite mensili")
plt.xlabel("Mese")
plt.ylabel("Vendite")

plt.show()