import requests

BASE_URL = "https://fakeapi.net"

def get_categories():
    response = requests.get(f"{BASE_URL}/products/categories")
    response.raise_for_status()
    return response.json()

def get_products_by_category(category):
    response = requests.get(f"{BASE_URL}/products/category/{category}?limit=100")
    response.raise_for_status()
    data = response.json()
    
    if isinstance(data, dict) and "data" in data:
        return data["data"]
    return data

def get_product_detail(product_id):
    response = requests.get(f"{BASE_URL}/products/{product_id}")
    response.raise_for_status()
    return response.json()

def mostra_categorie(categorie):
    print("\n" + "="*40)
    print("       CATEGORIE DISPONIBILI")
    print("="*40)
    for i, cat in enumerate(categorie, start=1):
        print(f"  {i} - {cat}")
    print("="*40)

def mostra_prodotti(prodotti):
    print("\n" + "-"*50)
    print(f"  {'ID':<6} {'NOME':<30} {'PREZZO':>10}")
    print("-"*50)
    for p in prodotti:
        nome = p.get("title", "N/A")[:28]
        print(f"  {p['id']:<6} {nome:<30} €{p.get('price', 0):>9.2f}")
    print("-"*50)

def mostra_dettaglio(prodotto):
    print("\n" + "="*50)
    print("       DETTAGLIO PRODOTTO")
    print("="*50)
    print(f"  ID:          {prodotto.get('id')}")
    print(f"  Nome:        {prodotto.get('title')}")
    print(f"  Prezzo:      €{prodotto.get('price', 0):.2f}")
    print(f"  Categoria:   {prodotto.get('category')}")
    print(f"  Brand:       {prodotto.get('brand', 'N/A')}")
    print(f"  Descrizione: {prodotto.get('description', 'N/A')}")
    print("="*50)

def main():
    print("Benvenuto nel negozio ")

    while True:
        
        try:
            categorie = get_categories()
        except Exception as e:
            print(f"Errore nel recupero delle categorie: {e}")
            return

        mostra_categorie(categorie)

        while True:
            scelta = input("\nScegli il numero della categoria (o 'q' per uscire): ").strip()
            if scelta.lower() == 'q':
                print("Arrivederci!")
                return
            if not scelta.isdigit() or not (1 <= int(scelta) <= len(categorie)):
                print(f"⚠️  Inserisci un numero tra 1 e {len(categorie)}.")
                continue
            break

        categoria_scelta = categorie[int(scelta) - 1]
        print(f"\n⏳ Carico i prodotti della categoria '{categoria_scelta}'...")

        try:
            prodotti = get_products_by_category(categoria_scelta)
        except Exception as e:
            print(f"Errore nel recupero dei prodotti: {e}")
            continue

        if not prodotti:
            print("Nessun prodotto trovato in questa categoria.")
            continue

        mostra_prodotti(prodotti)

        
        ids_validi = [str(p["id"]) for p in prodotti]

        while True:
            print("\nOpzioni:")
            print("  • Inserisci l'ID di un prodotto per vedere il dettaglio")
            print("  • Premi INVIO per tornare alle categorie")
            scelta2 = input("Scelta: ").strip()

            if scelta2 == "":
                break  

            if scelta2 not in ids_validi:
                print(f"⚠️  ID non valido. Scegli un ID dalla lista sopra.")
                continue

            try:
                prodotto = get_product_detail(int(scelta2))
            except Exception as e:
                print(f"Errore nel recupero del prodotto: {e}")
                continue

            mostra_dettaglio(prodotto)

            input("\nPremi INVIO per continuare...")
            break  

if __name__ == "__main__":
    main()