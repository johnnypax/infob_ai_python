import pandas as pd
import seaborn as sn
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "ore_studio": [1, 2, 3, 4, 5, 6, 7, 8, 9],
    "voto": [17, 19, 18, 22, 24, 23, 27, 29, 28],
    "modalita": [
        "Online", "Presenza", "Online",
        "Presenza", "Online", "Presenza",
        "Online", "Presenza", "Ibrido"
    ]
})

sn.scatterplot(data=df, x="ore_studio", y="voto", hue="modalita", style="modalita")

plt.title("Relazione tra ore di studio e voto")
plt.xlabel("Ore di studio")
plt.ylabel("Voto esame")

plt.show()
