#%%
import pandas as pd
idades = [32, 38, 30, 30, 31, 35, 25, 29, 31, 37, 27, 23, 36, 33, 39]
nomes = ["Ana", "Bruno","Catarina", "Diego", "Elena", 
    "Felipe", "Gabriela", "Hugo", "Isabel", "João", 
    "Karina", "Leonardo", "Marina", "Nuno", "Téo"]

# %%
series_idades = pd.Series(idades)
series_nomes = pd.Series(nomes)

# %%
df = pd.DataFrame()           # varal de roupas :D
df['idades'] = series_idades  # primeira roupa estendida
df

# %%
df['nomes'] = series_nomes
df

# %%
df.iloc[0]

# %%
df.iloc[0]['nomes']

# %%
