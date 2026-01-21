# %%
import pandas as pd

# %%
idades = [32, 38, 30, 30, 31, 35, 25, 29, 31, 37, 27, 23, 36, 33, 39]
series_idades = pd.Series(idades)
series_idades

# %%
# Imprimindo a primeira e última idade da lista
idades[0]
idades[-1]

# %%
# Imprimindo a primeira e última idade da series
series_idades[0]  # índicies de series funcionam da mesma maneira de chaves do dicionário
series_idades[-1] # não funciona para series

# %%
series_idades = series_idades.sort_index()
series_idades

# %%
series_idades[0]

# %%
series_idades.iloc[0]   # usa como posição e não como índice
series_idades.iloc[-1]  # ignora as chaves de índice

# %%
series_idades.iloc[:3]

# %%
indexs = ["Ana", 
    "Bruno", 
    "Catarina", 
    "Diego", 
    "Elena", 
    "Felipe", 
    "Gabriela", 
    "Hugo", 
    "Isabel", 
    "João", 
    "Karina", 
    "Leonardo", 
    "Marina", 
    "Nuno",
    "Téo"]

# %%
series_idades = pd.Series(idades, index = indexs)
series_idades

# %%
series_idades['Téo']

# %%
series_idades.iloc[0]

# %%
