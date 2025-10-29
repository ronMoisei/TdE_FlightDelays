from database.DB_connect import DBConnect
from model.Arco import Arco
from model.product import Product


class DAO():

    @staticmethod
    def getAllProducts():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT * from products p order by p.product_id asc"""

        cursor.execute(query)

        for row in cursor:
            result.append(Product(**row))

        cursor.close()
        conn.close()
        return result

if __name__ == '__main__':
    prodotti = DAO.getAllProducts()

    for n in prodotti:
        print(n)