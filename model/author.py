from dataclasses import dataclass


@dataclass
class Author:
    author_id : int    #int/str lo vedo su Dbeaver, cliccando sulla tabella e poi andando su proprietà
    name : str

    def __str__(self):
        return f"{self.name} ({self.author_id})"

    def __hash__(self):  #serve se voglio scrivere dei nodi del grafo
        return hash(self.author_id)

    #def __lt__(self,other):  #per ordinare alfabeticamente, oppure posso farlo nella query SQL con la clausola order by
        return self.author_id < other.author_id