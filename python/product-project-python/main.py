import json


def load_data(filename) ->list:
    with open(filename, "r", encoding="utf-8") as f:
        return json.load(f)
    

def save_data(filename, data: list) -> None:
    with open(filename, "w", encoding="utf-8") as f: 
        json.dump(data, f, indent=4, ensure_ascii=False)


def initialize_products():
    default_products = [
        {"id": 1, "nom": "COMPUTER", "prix": 8000},
        {"id": 2, "nom": "PHONE", "prix": 4000},
        {"id": 3, "nom": "CALCULATRICE", "prix": 800},
        {"id": 4, "nom": "CASQUE", "prix": 500},
        {"id": 5, "nom": "SORIS", "prix": 300},
        {"id": 6, "nom": "Laptop Dell XPS 15", "prix": 15000},
    ]
    save_data("products.json", default_products)


def display_products(products):
    print("\n=== PRODUCTS DISPONIBLES ===")
    if not products:
        print("Aucun produit disponible.")
        return
    for p in products:
        print(f"ID: {p['id']} | {p['nom']} - {p['prix']} DH")
    print("-" * 35)
def display_cart(cart, products):
    print("\n=== VOTRE PANIER ===")
    if not cart:
        print("Le panier est vide.")
        return 0
    
    total = 0
    for item in cart:
        for p in products:
            if p["id"] == item["id"]:
                sous_total = p["prix"] * item["qty"]
                total += sous_total
                print(f"{p['nom']} x{item['qty']} = {sous_total} DH")
                break
    print("----------------------")
    print(f"TOTAL: {total} DH")
    return total
def add_to_cart(cart, product_id, qty):
    for item in cart:
        if item["id"] == product_id:
            item["qty"] += qty
            save_data("cart.json", cart)
            print("Quantite mise a jour dans le panier.")
            return
    cart.append({"id": product_id, "qty": qty})
    save_data("cart.json", cart)
    print("Produit ajoute au panier.")


def remove_from_cart(cart:list, product_id:int):
    
    for item in cart:
        if item["id"] == product_id:
            cart.remove(item)
            save_data("cart.json", cart)
            print("Produit retire du panier.")
            return
        
    print("Produit non trouve dans le panier.")


def checkout(cart, products):
    if not cart:
        print("Le panier est vide. Impossible de faire checkout.")
        return
    total = display_cart(cart, products)
    confirm = input("\nConfirmer l'achat? o/n: ")
    if confirm.lower() == "o":
        cart.clear()
        save_data("cart.json", cart)
        print("Merci pour votre achat! Panier vide.")
    else:
        print("Achat annule.")


def add_product(products:  list = []):
    print("\n=== AJOUTER NOUVEAU PRODUIT ===")

    nom = input("Nom du produit: ")
    prix = int(input("Prix du produit: "))
    
    if products:
        new_id = max(p["id"] for p in products) + 1
    else:
        new_id = 1

    new_product = {"id": new_id, "nom": nom, "prix": prix}
    products.append(new_product)

    save_data("products.json", products)
    print(f"Produit '{nom}' ajoute avec ID: {new_id}")


def menu_principal():
    initialize_products() 
    while True:
        products = load_data("products.json")
        cart = load_data("cart.json")
        print("\n====== MENU PRINCIPAL ======")
        print("1. Consulter les produits")
        print("2. Ajouter au panier")
        print("3. Afficher le panier")
        print("4. Supprimer du panier")
        print("5. Checkout")
        print("6. Ajouter nouveau produit")
        print("7. Quitter")
        
        choix = input("Choisir option: ")
        
        if choix == "1":
            display_products(products)
        elif choix == "2":
            display_products(products)
            prod_id = int(input("ID du produit: "))
            qty = int(input("Quantite: "))
            if (p["id"] == prod_id for p in products):
                add_to_cart(cart, prod_id, qty)
            else:
                print("ID produit invalide!")
            
        elif choix == "3":
            display_cart(cart, products)
        elif choix == "4":
            display_cart(cart, products)
            prod_id = int(input("ID du produit a supprimer: "))
            remove_from_cart(cart, prod_id)
        elif choix == "5":
            checkout(cart, products)
        elif choix == "6":
            add_product(products)
        elif choix == "7":
            print("Au revoir!")
            break
        else:
            print("Option invalide!")
menu_principal()