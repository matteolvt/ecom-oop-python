from ecom_class import Database, Produit, Client, Panier, Commande
import uuid

db = Database('', '', '', '')

produit_model  = Produit(db)
client_model   = Client(db)
panier_model   = Panier(db)
commande_model = Commande(db)

print("\n========== PRODUITS ==========")

id = produit_model.insert({'nom': 'MacBook Pro', 'prix': 2499.99})
print(f"Insert produit => ID: {id}")

p = produit_model.find_by_id(id)
print(f"FindById => {p['nom']} - {p['prix']}€")

produit_model.update(id, {'nom': 'MacBook Pro M3', 'prix': 2799.99})
print("Update => OK")

all = produit_model.find_all()
print(f"FindAll => {len(all)} produit(s)")

produit_model.delete_by_id(id)
print("DeleteById => OK")

print("\n========== CLIENTS ==========")

id = client_model.insert({
    'name':     'Olivrozet',
    'surname':  'Matteo',
    'email':    f'matteo_{uuid.uuid4().hex[:6]}@studio1921.fr',
    'password': 'secret123',
    'adresse':  '19 Rue de la Paix, Lyon'
})
print(f"Insert client => ID: {id}")

c = client_model.find_by_id(id)
print(f"FindById => {c['surname']} {c['name']}")

client_model.update(id, {'adresse': '21 Rue du Rhône, Lyon'})
print("Update => OK")

all = client_model.find_all()
print(f"FindAll => {len(all)} client(s)")

client_model.delete_by_id(id)
print("DeleteById => OK")

print("\n========== PANIERS ==========")

client_id = client_model.insert({
    'name':     'Test',
    'surname':  'User',
    'email':    f'test_{uuid.uuid4().hex[:6]}@test.fr',
    'password': 'test',
    'adresse':  'Lyon'
})

id = panier_model.insert({'total': 0, 'client_id': client_id})
print(f"Insert panier => ID: {id}")

pan = panier_model.find_by_id(id)
print(f"FindById => panier #{pan['id']} client_id: {pan['client_id']}")

panier_model.update(id, {'total': 150.00})
print("Update total => OK")

all = panier_model.find_all()
print(f"FindAll => {len(all)} panier(s)")

panier_model.delete_by_id(id)
print("DeleteById => OK")

print("\n========== COMMANDES ==========")

panier_id = panier_model.insert({'total': 0, 'client_id': client_id})

id = commande_model.insert({
    'total':     299.99,
    'client_id': client_id,
    'panier_id': panier_id
})
print(f"Insert commande => ID: {id}")

cmd = commande_model.find_by_id(id)
print(f"FindById => commande #{cmd['id']} total: {cmd['total']}€")

commande_model.update(id, {'total': 349.99})
print("Update total => OK")

all = commande_model.find_all()
print(f"FindAll => {len(all)} commande(s)")

commande_model.delete_by_id(id)
print("DeleteById => OK")

panier_model.delete_by_id(panier_id)
client_model.delete_by_id(client_id)

print("\n✅ Tous les tests CRUD sont OK !\n")