import networkx as nx
from database.DAO import DAO


class Model:
    def __init__(self):
        self._lista_autori = []
        self._dizionario_autori = {}
        self._grafo = None

    def createGraph(self):
        if len(self._lista_autori) != 0:  #vado a leggere la lista dal DAO solo se non l'ho già fatto
            pass

        else: #se non ancora letti
            self._lista_autori = DAO.read_all_authors()
            for a in self._lista_autori:
                self._dizionario_autori[a.author_id] = a


        if self._grafo is not None: #se c'è già il grafo, lo restituisco
            return self._grafo
        #oppure costruisco il grafo se non l'ho già fatto
        self._grafo = nx.Graph()

        #Aggiungo i nodi
        self._grafo.add_nodes_from(self._lista_autori)  #per farlo gli autori devono essere oggetti hashable

        #Aggiungo gli archi
        collaborations = DAO.read_all_collaborations(self._dizionario_autori)
        for c in collaborations:
            self._grafo.add_edge(c.a1, c.a2, p = c.p)

        return self._grafo

    def getTopCollaborations(self):  #Estrarre le 20 collaborazioni con peso maggiore
        collabs = DAO.read_all_collaborations(self._dizionario_autori)

        #prima ordino le collaborazioni poi prendo le 20 migliori (peso maggiore)
        sorted_collabs = sorted(collabs, key = lambda c:c.p, reverse = True)

        top_collabs = []
        for i in range (0, 20):
            top_collabs.append(sorted_collabs[i])
        return top_collabs



