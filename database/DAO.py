from database.DB_connect import DBConnect
from model.arco import Arco
from model.race import Race


class DAO():

    @staticmethod
    def getAllRaces():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT * from races r order by r.name asc"""

        cursor.execute(query)

        for row in cursor:
            result.append(Race(**row))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getAllRaceNodesClassificati(year, minTeams, idMapRaces):
        """
        Restituisce le gare dell'anno 'year' in cui almeno 'minTeams'
        scuderie hanno avuto almeno un pilota classificato (positionOrder non NULL).
        Usa idMapRaces per tradurre raceId -> oggetto Race.
        """
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)

        query = """
        SELECT t.raceId, t.name, t.round, t.date, COUNT(*) AS N
        FROM (
            SELECT r.raceId, r.name, r.round, r.date, re.constructorId, COUNT(*) AS cnt
            FROM races r, results re
            WHERE r.raceId = re.raceId
              AND YEAR(r.date) = %s
              AND re.positionOrder IS NOT NULL
            GROUP BY r.raceId, r.name, r.round, r.date, re.constructorId
        ) t
        GROUP BY t.raceId, t.name, t.round, t.date
        HAVING N >= %s
        ORDER BY t.round
        """

        cursor.execute(query, (year, minTeams))

        for row in cursor:
            # prendo l'oggetto Race già pronto dalla mappa
            result.append(idMapRaces[row["raceId"]])

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getAllRaceNodesPitstop(year, minTeams, idMapRaces):
        """
        Restituisce le gare dell'anno 'year' in cui almeno 'minTeams'
        scuderie hanno effettuato almeno un pit-stop.
        Usa idMapRaces per tradurre raceId -> oggetto Race.
        """
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)

        query = """
        SELECT t.raceId, t.name, t.round, t.date, COUNT(*) AS N
        FROM (
            SELECT r.raceId, r.name, r.round, r.date, re.constructorId, COUNT(*) AS cnt
            FROM races r, pitstops p, results re
            WHERE r.raceId = p.raceId
              AND re.raceId = p.raceId
              AND re.driverId = p.driverId
              AND YEAR(r.date) = %s
            GROUP BY r.raceId, r.name, r.round, r.date, re.constructorId
        ) t
        GROUP BY t.raceId, t.name, t.round, t.date
        HAVING N >= %s
        ORDER BY t.round
        """

        cursor.execute(query, (year, minTeams))

        for row in cursor:
            result.append(idMapRaces[row["raceId"]])

        cursor.close()
        conn.close()
        return result
    @staticmethod
    def getAllEdgesV1_Classificati(idMapRaces: dict[int, object]):
        """
        Archi tra gare presenti in idMapRaces.
        Peso = # scuderie in comune con ≥1 pilota classificato.
        """
        conn = DBConnect.get_connection()
        cur = conn.cursor(dictionary=True)

        q = """
        SELECT DISTINCT re.raceId, re.constructorId
        FROM results re
        WHERE re.positionOrder IS NOT NULL
        """
        cur.execute(q)
        rows = list(cur)
        cur.close(); conn.close()

        # filtra sui vertici già scelti
        rc = {}
        node_ids = set(idMapRaces.keys())
        for r in rows:
            rid = r["raceId"]
            if rid in node_ids:
                rc.setdefault(rid, set()).add(r["constructorId"])

        from itertools import combinations
        result = []
        for g1, g2 in combinations(sorted(rc.keys()), 2):
            w = len(rc[g1] & rc[g2])
            if w > 0:
                result.append(Arco(idMapRaces[g1], idMapRaces[g2], w))
        return result

    @staticmethod
    def getAllEdgesV1_Pit(idMapRaces: dict[int, object]):
        """
        Archi tra gare presenti in idMapRaces.
        Peso = # scuderie in comune che hanno effettuato ≥1 pit-stop.
        """
        conn = DBConnect.get_connection()
        cur = conn.cursor(dictionary=True)

        q = """
        SELECT DISTINCT p.raceId, re.constructorId
        FROM pitstops p
        JOIN results re
          ON re.raceId = p.raceId AND re.driverId = p.driverId
        """
        cur.execute(q)
        rows = list(cur)
        cur.close(); conn.close()

        rc = {}
        node_ids = set(idMapRaces.keys())
        for r in rows:
            rid = r["raceId"]
            if rid in node_ids:
                rc.setdefault(rid, set()).add(r["constructorId"])

        from itertools import combinations
        result = []
        for g1, g2 in combinations(sorted(rc.keys()), 2):
            w = len(rc[g1] & rc[g2])
            if w > 0:
                result.append(Arco(idMapRaces[g1], idMapRaces[g2], w))
        return result



if __name__ == '__main__':
    DAO = DAO()
    print(DAO.getAllRaces())