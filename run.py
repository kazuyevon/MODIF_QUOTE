import requests
import sys
from login_ing import get_login

# Ce script permet de réattribuer un devis (quote) existant à un autre compte client.
# Il est utile lorsqu'un devis a été créé pour le mauvais compte ou qu'un transfert est nécessaire.

# Récupération des identifiants de connexion (headers d'authentification)
headers = get_login()
if headers is None:
    input("Problème de login")
    sys.exit()

id = 0
# Demande le code du compte de destination (celui à qui le devis sera réattribué)
account_code = input("Veuillez entrer le code de compte ex PART2200016508 ou PART1600000161 : ")

# ÉTAPE 1 : Récupérer les informations du compte client de destination
# On utilise l'API pour rechercher le client via son code de compte unique.
url = f"https://api.imprimerie-europeenne.com/v1/backend/customers?contain=Accounts[id,account_name,account_code,company_name],Accounts.AccountGroups[id,short_name],Accounts.AccountTypes[id,is_pro]&fields=id,account_id,email,is_account_master,have_marker,is_blocked,created_at,updated_at,firstname,lastname&search={account_code}&action=with_orders_counters&is_blocked=false&page=1&order=-created_at&limit=10"

response = requests.get(
    url,
    headers=headers)

if response.status_code != 200:
    print("La connexion à l'API a échoué lors de la recherche du client.")
else:
    print("La connexion à l'API a réussi (Recherche Client).")
    # On récupère les données du premier résultat correspondant
    data = response.json()['data'][0]
    account_id = data['id']
    account_code = data['account']['account_code']
    account_name = data['account']['account_name']
    account_company_name = data['account']['company_name']
    
    # ÉTAPE 2 : Récupérer les informations du devis à modifier
    quote_number = input("Veuillez entrer le numéro de devis ex DEV-GF24000092 : ")
    print(f"Le numéro de devis entré est : {quote_number}")

    url_quote = f"https://api.imprimerie-europeenne.com/v1/backend/quotes?contain=QuoteItems,Accounts[id,account_name,company_name,account_code],QuoteItems.Orders[id,quote_item_id,ordered_on]&search={quote_number}&page=1&order=-updated_at&limit=10"
    response_quote = requests.get(
        url_quote,
        headers=headers)
    
    if response_quote.status_code != 200:
        print("La connexion à l'API a échoué lors de la récupération du devis.")
    else:
        print("La connexion à l'API a réussi (Récupération Devis).")
        # On récupère les données du devis
        data_quote = response_quote.json()['data'][0]
        id_quote = data_quote['id']
        
        # Affichage des anciennes informations pour suivi
        quote_account_name = data_quote['account']['account_name']
        print(f"Ancien titulaire du devis : {quote_account_name}")

        # ÉTAPE 3 : Préparer les nouvelles données pour le devis
        # On remplace l'ID et les informations du compte par celles du compte de destination.
        data_quote['account_id'] = account_id
        data_quote['account']['id'] = account_id
        data_quote['account']['account_name'] = account_name
        data_quote['account']['company_name'] = account_company_name
        data_quote['account']['account_code'] = account_code

        # Log des données modifiées (pour debug ou validation avant envoi)
        print("Nouvelles données préparées pour le devis :")
        print(str(data_quote))
    
    # ÉTAPE 4 : Mise à jour du devis via l'API (commenté pour sécurité)
    # url_update_quote = f"https://api.imprimerie-europeenne.com/v1/backend/quotes/{id_quote}"
    # update = requests.put(
    #     url_update_quote,
    #     headers=headers,
    #     json=data_quote) # On enverrait l'objet JSON complet



