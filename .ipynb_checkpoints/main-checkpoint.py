import pandas as pd

data = {
    "Nom": ["Ali", "Sara", "Ali", "John", "Sara"],
    "Age": [25, None, 25, 22, None],
    "Departement": ["IT", "HR", "IT", "Finance", "HR"],
    "Salaire": [2000, 3000, 2000, 2500, 3000]
}

df = pd.DataFrame(data)

# 1. Supprimer les doublons
df = df.drop_duplicates()
# 2. Remplacer les valeurs nulles
moyenne_age = df["Age"].mean()
df["Age"] = df["Age"].fillna(moyenne_age)
# 3. Calculer la moyenne des salaires
df.groupby("Departement")["Salaire"].mean()