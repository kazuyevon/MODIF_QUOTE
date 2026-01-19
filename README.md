# Modification de Devis (MODIF_QUOTE)

Ce script Python permet d'automatiser la réattribution d'un devis existant à un autre compte client via l'API de l'Imprimerie Européenne.

## Problématique Métier

Dans la gestion quotidienne des commandes, il arrive qu'un devis soit généré pour un compte client par erreur, ou qu'un client souhaite transférer un devis vers un nouveau compte pro. Modifier manuellement toutes les informations d'un devis (ID du compte, nom de l'entreprise, adresses, etc.) dans l'interface d'administration peut être long et sujet à l'erreur.

Ce script simplifie ce processus en permettant de :
1. Rechercher le compte de destination par son code (ex: PART22...).
2. Récupérer l'intégralité des données d'un devis existant.
3. Injecter les coordonnées du nouveau compte dans le devis.

## Prérequis

- Python 3.x
- Les dépendances listées dans `requirements.txt`
- Le fichier `login_ing.py` configuré pour l'authentification.

## Installation

```bash
pip install -r requirements.txt
```

## Utilisation

1. Lancez le script :
   ```bash
   python run.py
   ```
2. Entrez le **code du compte client** de destination à l'invite.
3. Entrez le **numéro de devis** à modifier.
4. Le script affichera la structure de données prête à être envoyée.

> [!IMPORTANT]
> Par sécurité, l'envoi effectif de la mise à jour (requête `PUT`) est commenté par défaut dans `run.py`. Une fois les données vérifiées, décommentez la section relative à l'Étape 4.
