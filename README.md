# OOP E-Commerce — Python

Exercice de programmation orientée objet en Python — modélisation d'un système e-commerce avec persistance en base de données via `mysql-connector-python`.

## Architecture

```
Database        → Gestion de la connexion MySQL
Model           → Classe mère avec les méthodes CRUD génériques
├── Produit     → extends Model (table: produits)
├── Client      → extends Model (table: clients)
├── Panier      → extends Model (table: paniers)
└── Commande    → extends Model (table: commandes)
```

## Structure des fichiers

```
e-com_python/
├── ecom_class.py       → Classes (Database, Model, Produit, Client, Panier, Commande)
├── ecom_object.py      → Tests CRUD en ligne de commande
└── README.md
```

## Prérequis

- Python 3.x
- MAMP (MySQL sur le port 8889)
- `mysql-connector-python`

## Installation

1. Cloner le repo
2. Installer la dépendance :

```bash
pip install mysql-connector-python
```

3. Créer une base de données `OOP` dans phpMyAdmin et importer le schéma SQL (voir le repo PHP)
4. Renseigner vos credentials dans `ecom_object.py` :

```python
db = Database('127.0.0.1', 'votre_user', 'votre_password', 'OOP')
```

## Lancer les tests

```bash
python ecom_object.py
```

## Méthodes CRUD disponibles

| Méthode            | Description                           |
| ------------------ | ------------------------------------- |
| `find_all()`       | Récupère tous les enregistrements     |
| `find_by_id(id)`   | Récupère un enregistrement par son id |
| `insert(data)`     | Crée un nouvel enregistrement         |
| `update(id, data)` | Modifie un enregistrement existant    |
| `delete_by_id(id)` | Supprime un enregistrement par son id |

## Différences avec la version PHP

| PHP                     | Python                   |
| ----------------------- | ------------------------ |
| `$this`                 | `self`                   |
| `__construct()`         | `__init__()`             |
| `protected`             | `_attribut` (convention) |
| `parent::__construct()` | `super().__init__()`     |
| `PDO`                   | `mysql.connector`        |
| `extends`               | `class Fille(Mere)`      |
