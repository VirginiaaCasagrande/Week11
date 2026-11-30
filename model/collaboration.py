from model.author import Author
from dataclasses import dataclass

@dataclass
class Collaboration:
    a1 : Author   #Object Relational Mapping, anzichè memorizzare l'id dell'autore, memorizzo direttamente l'oggetto Author
    a2 : Author
    p : int

    def __str__(self):
        print (f'{self.a1} - {self.a2}: {self.p}')