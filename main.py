import json
import os
FICHIER = "void_memory.json"
def charger_memoire():
    if os.path.exists(FICHIER):
        with open(FICHIER, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}
def sauvegarder_memoire(memoire):
    with open(FICHIER, "w", encoding="utf-8") as f:
        json.dump(memoire, f, ensure_ascii=False, indent=4)
memoire = charger_memoire()
def repondre(message):
    texte = message.lower().strip()
    if texte.startswith("retiens que "):
        info = message[11:].strip()
        memoire[str(len(memoire) + 1)] = info
        sauvegarder_memoire(memoire)
        return "Information enregistrée."
    if "que sais-tu de moi" in texte:
        if not memoire:
            return "Je ne sais encore rien sur toi."
        return "\n".join(memoire.values())
    if "bonjour" in texte or "salut" in texte:
        return "Salut ! Je suis VOID AI."
    if "ton nom" in texte:
        return "Je m'appelle VOID AI."
    if "comment ça va" in texte:
        return "Je fonctionne parfaitement !"
    if "aide" in texte:
        return "Commandes : retiens que..., que sais-tu de moi, quitter."
    return "Je n'ai pas encore appris à répondre à cette question."
print("VOID AI démarrée.")
print("Écris 'aide' pour voir les commandes.")
while True:
    message = input("\nToi : ")
    if message.lower() == "quitter":
        print("VOID AI : À bientôt !")
        break
    print("VOID AI :", repondre(message))
