import pandas as pd
import duckdb as db

connexion = db.connect(r"C:\Users\Public\Documents\Data_Analyst_Alix\Projet\PROJET RECOUVREMENT\sql\Recouvrement.duckdb", read_only = True)

resultat = connexion.execute("""SELECT COUNT(*) FROM main.collection_actions_new""").fetchone()

print(resultat)

df = connexion.execute("""SELECT * FROM main.collection_actions_new""").df()


Val_manq = df.isna().sum()