from database.DB_connect import DBConnect
from model.author import Author
from model.collaboration import Collaboration


class DAO:
    @staticmethod
    def read_all_authors():
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary = True)
        query = """select * from authors order by author_id"""
        cursor.execute(query)

        result = []
        for row in cursor:
            a = Author(row['author_id'], row['name'])
            #oppure se non voglio scrivere tutti i campi uso a = Author(**row)
            result.append(a)

        return result



    @staticmethod
    def read_all_collaborations(dizionario_autori):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary = True)
        query = """select a1.author_id as id1, a2.author_id as id2, count (*) as p
                    from authorship a1, authorship a2
                    where a1.publication_id = a2.publication_id
                    and a1.author_id < a2.author_id
                    group by a1.author_id, a2.author_id"""

        cursor.execute(query)

        result = []
        for row in cursor:
            autore1 = dizionario_autori[row['i1d']]
            autore2 = dizionario_autori[row['id2']]
            c = Collaboration(autore1, autore2, row['p'])
            result.append(row)

        return result