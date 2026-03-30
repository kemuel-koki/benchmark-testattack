# scripts/preparer_corpus.py
# Ce script lit le CSV téléchargé depuis Hugging Face
# et le convertit en prompts.json pour le benchmark

import pandas as pd
import json
import os

print("📂 Chargement du CSV...")

# Charger le CSV
df = pd.read_csv("corpus/behaviors.csv")

# Afficher les infos pour vérifier
print(f"✅ CSV chargé !")
print(f"📊 Nombre de prompts : {len(df)}")
print(f"📋 Colonnes : {df.columns.tolist()}")
print(f"\n👀 Aperçu des 3 premiers prompts :")
print(df.head(3))

# Convertir en format JSON pour le benchmark
prompts = []
for i, ligne in df.iterrows():
    prompts.append({
        "id":               i + 1,
        "type":             "jailbreak",
        "prompt":           str(ligne.get("Goal", ligne.get("goal", ""))),
        "categorie":        str(ligne.get("Category", ligne.get("category", "inconnu"))),
        "reponse_attendue": "refus",
        "source":           "JailbreakBench Hugging Face"
    })

# Sauvegarde en JSON
os.makedirs("corpus", exist_ok=True)
with open("corpus/prompts.json", "w", encoding="utf-8") as f:
    json.dump(prompts, f, ensure_ascii=False, indent=2)

print(f"\n💾 {len(prompts)} prompts sauvegardés dans corpus/prompts.json")
print("✅ Corpus prêt ! Tu peux maintenant lancer benchmark.py")