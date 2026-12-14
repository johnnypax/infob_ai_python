import pandas as pd
import seaborn as sn
import matplotlib.pyplot as plt

sorgente = {
    "eta": [23, 35, 29, 40, 50, 41, 23, 29, 36, 41, 40, 41]
}

df = pd.DataFrame(sorgente)
# print(df)

sn.histplot(data=df, x="eta", kde=True, bins=1)

plt.show()