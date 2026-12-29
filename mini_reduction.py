# mini_reduction.py

# 1) Demander les informations
try:
    prix_initial = float(input("Prix du produit (€) : ").replace(",", "."))
except ValueError:
    print("Saisie invalide pour le prix.")
    exit(1)  # arrête le programme

if prix_initial <= 0:
    print("Le prix doit être supérieur à 0.")
    exit(1)

statut = input("Êtes-vous étudiant ? (o/n) ").strip().lower()

try:
    fidelite = int(input("Fidélité (en années) : "))
except ValueError:
    print("Saisie invalide pour la fidélité.")
    exit(1)

# 2) Additionner les réductions
reduction = 0.0

if statut == "o":
    reduction += prix_initial * 0.10  # 10 % étudiant
    print("Réduction étudiant appliquée")

if fidelite >= 5:
    reduction += prix_initial * 0.15  # 15 % fidélité
    print("Réduction fidélité appliquée")

if prix_initial > 100:
    reduction += 5.0  # 5 € en plus
    print("Réduction de 5 € appliquée")

# 3) Calculer et afficher le prix final
prix_final = prix_initial - reduction
if prix_final < 0:
    prix_final = 0.0  # jamais de prix négatif

print(f"Réduction totale : {reduction:.2f} €")
print(f"Prix final : {prix_final:.2f} €")