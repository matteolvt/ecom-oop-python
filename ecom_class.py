import mysql.connector

class Database:
    def __init__(self, host, username, password, dbname):
        self.host = host
        self.username = username
        self.password = password
        self.dbname = dbname
        
        try:
            self.cnx = mysql.connector.connect(
                host=self.host,
                user=self.username,
                password=self.password,
                database=self.dbname,
                port=8889
            )
        except mysql.connector.Error as e:
            print(f"Erreur de connexion : {e}")

    def get_cnx(self):
        return self.cnx

class Model:
    def __init__(self, database):
        self._db = database.get_cnx()
        self._table = None

    def find_all(self):
        cursor = self._db.cursor(dictionary=True)
        query = f"SELECT * FROM {self._table}"
        cursor.execute(query)
        return cursor.fetchall()
    
    def find_by_id(self, id):
        cursor = self._db.cursor(dictionary=True)
        query = f"SELECT * FROM {self._table} WHERE id = %s"
        cursor.execute(query, (id,))
        return cursor.fetchone()
    
    def delete_by_id(self, id):
        cursor = self._db.cursor()
        query = f"DELETE FROM {self._table} WHERE id = %s"
        cursor.execute(query, (id,))
        self._db.commit()
        return cursor.rowcount

    def insert(self, data):
        cursor = self._db.cursor()
        columns = ', '.join(data.keys())
        placeholders = ', '.join(['%s'] * len(data))
        query = f"INSERT INTO {self._table} ({columns}) VALUES ({placeholders})"
        cursor.execute(query, tuple(data.values()))
        self._db.commit()
        return cursor.lastrowid
    
    def update(self, id, data):
        cursor = self._db.cursor()
        set_clause = ', '.join([f"{key} = %s" for key in data.keys()])
        query = f"UPDATE {self._table} SET {set_clause} WHERE id = %s"
        cursor.execute(query, tuple(data.values()) + (id,))
        self._db.commit()
        return cursor.rowcount


class Produit(Model):
    def __init__(self, database):
        super().__init__(database)
        self._table = 'produits'

class Client(Model):
    def __init__(self, database):
        super().__init__(database)
        self._table = 'clients'

class Panier(Model):
    def __init__(self, database):
        super().__init__(database)
        self._table = 'paniers'

class Commande(Model):
    def __init__(self, database):
        super().__init__(database)
        self._table = 'commandes'