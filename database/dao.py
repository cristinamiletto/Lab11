from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def get_all_stazioni():
        """
        Restituisce tutte le stazioni
        :return: dizionario {id: Stazione}
        """
        conn = DBConnect.get_connection()
        result = {}

        cursor = conn.cursor(dictionary=True)
        query = """SELECT * FROM stazione ORDER BY id"""
        cursor.execute(query)

        for row in cursor:
            result[row["id"]] = Stazione(**row)

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_tratte_fino_anno(year: int):
        """
        Restituisce le tratte inaugurate fino all'anno indicato (compreso)
        :param year: anno limite
        :return: lista di oggetti Tratta
        """
        conn = DBConnect.get_connection()
        result = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT * FROM tratta WHERE anno <= %s"""
        cursor.execute(query, (year,))

        for row in cursor:
            result.append(Tratta(**row))

        cursor.close()
        conn.close()
        return result


