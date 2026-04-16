import requests
import time

# L'URL de ton serveur local (par défaut Uvicorn tourne sur le port 8000)
URL = "http://127.0.0.1:8000/"

# Un scénario complet de déplacement pour le tracteur
instructions = [
    "S(0, 0, N)",  # Initialise le tracteur en (0,0) face au Nord
    "A(5)",        # Avance de 5 cases vers le Nord -> (0,5)
    "D",           # Tourne à droite (Est)
    "A(3)",        # Avance de 3 cases vers l'Est -> (3,5)
    "G",           # Tourne à gauche (Nord)
    "A(2)",        # Avance de 2 cases vers le Nord -> (3,7)
    "S(9, 9, O)"   # Téléportation en (9,9) face à l'Ouest
]

def run_simulation():
    print("🚜 Démarrage de la simulation du tracteur...\n")
    
    for instruction in instructions:
        print(f"Envoi de l'instruction : {instruction}")
        try:
            # Envoi de la requête POST avec le texte brut
            response = requests.post(URL, data=instruction.encode('utf-8'))
            
            if response.status_code == 200:
                print(f"✅ Réponse : {response.json()}")
            else:
                print(f"❌ Erreur {response.status_code} : {response.text}")
                
        except requests.exceptions.ConnectionError:
            print("\n🚨 Impossible de se connecter au serveur.")
            print("Vérifie que ton API est bien lancée avec la commande : uvicorn main:app")
            break
            
        # On attend un peu entre chaque requête pour simuler un opérateur
        # et te laisser le temps de lire les logs de ton serveur

if __name__ == "__main__":
    run_simulation()