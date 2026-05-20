import json

def lire_produits():
      with open("products.json", "r", encoding="utf-8") as f:
          return json.load(f)


def sauvegarder_produits(liste):
      with open("products.json", "w", encoding="utf-8") as f:
          json.dump(liste, f, indent=4, ensure_ascii=False)

def afficher_produits():
      produits = lire_produits()
      print("\n--- list des produites ---")
      if not produits:
          print("Aucun produit enregistré.")
      for p in produits:
          print(f"ID: {p['id']} | Nom: {p['nom']} | Prix: {p['prix']} DH")
      print("-" * 50)


def rechercher_produit_par_id(id_produit):
      for p in lire_produits():
          if p["id"] == id_produit:
              return p
      return None


def afficher_produit_par_id():
      try:
          id_produit = int(input("Entrer l`ID du produit : "))
          produit = rechercher_produit_par_id(id_produit)
          if produit:
              print("\n===== PRODUIT =====")
              print(f"ID: {produit['id']}")
              print(f"Nom: {produit['nom']}")
              print(f"Prix: {produit['prix']} DH")
          else:
              print("Produit introuvable.")
      except ValueError:
          print("Erreur de saisie : veuillez entrer un nombre entier.")


def ajouter_produit():
     
      try:
          nom = input("Nom du produit : ").strip()
          if not nom:
              print("Le nom ne peut pas être vide.")
              return

          prix_str = input("Prix (en DH) : ").strip()
          prix = float(prix_str)
          if prix < 0:
              print("Le prix doit être positif ou nul.")
              return

          produits = lire_produits()
          nouvel_id = max((p["id"] for p in produits), default=0) + 1

          nouveau = {
              "id": nouvel_id,
              "nom": nom,
              "prix": prix
          }
          produits.append(nouveau)
          sauvegarder_produits(produits)

          print(f"Produit « {nom} » ajouté avec l’ID {nouvel_id}.")
      except ValueError:
          print("Erreur de saisie : le prix doit être un nombre.")


def menu_principal():
    
      while True:
          print("\n========== MENU ==========")
          print("1 - Lister les produits")
          print("2 - Ajouter un produit")
          print("3 - Rechercher un produit par ID")
          print("0 - Quitter")
          choix = input("Votre choix : ").strip()

          if choix == "1":
              afficher_produits()
          elif choix == "2":
              ajouter_produit()
          elif choix == "3":
              afficher_produit_par_id()
          elif choix == "0":
              print("good bye !")
              break


if __name__ == "__main__":
    menu_principal()