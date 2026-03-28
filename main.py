import pandas as pd
import random


df = pd.read_csv("C:/Temp/PythonProject/panda/Sales.csv")
# Nettoyer colonnes
df.columns = df.columns.str.strip()
df.columns = df.columns.str.replace(" ", "_")  # remplace les espaces par des underscores
# Nettoyer chiffres
df['Sales'] = df['Sales'].replace('[\$,]', '', regex=True).astype(float)
df['Profit'] = df['Profit'].replace('[\$,]', '', regex=True).astype(float)
# Colonnes numériques
colonnes_num = ['Units_Sold', 'Manufacturing_Price', 'Sale_Price',
                'Gross_Sales', 'Discounts', 'Sales', 'COGS', 'Profit']

# Nettoyer et convertir
for col in colonnes_num:
    df[col] = df[col].replace('[\$,]', '', regex=True).astype(float)

print(df.columns)
#df = pd.DataFrame(data)
print("=== Données initiales ===")
print(df)
#====================================================
print("==========================================")

df = pd.read_csv("C:/Temp/PythonProject/panda/Sales.csv")
print(df.head())  # Affiche les 5 premières lignes

#====================================================
print("==========================================")
Segment = random.choice(df["Segment"])
units_sold = random.randint(1, 100)
print("Segment :", Segment)
print("Units Sold :", units_sold)
print("==========================================")

#================================================
profit_par_pays = df.groupby("Country")["Profit"].sum()

print(profit_par_pays)

# Pays le plus rentable
print("Pays le plus rentable :", profit_par_pays.idxmax())

#====================================================
print("==========================================")

#ventes_par_mois = df.groupby("Month_Name")["Sales"].sum()

#print(ventes_par_mois)

#print("Meilleur mois :", ventes_par_mois.idxmax())
#====================================================
print("==========================================")

#pertes = df[df["Profit"] < 0]

#print(pertes)
#print("Nombre de pertes :", len(pertes))

#====================================================
print("==========================================")