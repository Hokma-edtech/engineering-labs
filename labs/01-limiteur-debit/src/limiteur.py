import time


class SeauDeJetons:
    def __init__(self, capacite: float, debit: float, horloge=time.monotonic):
        raise NotImplementedError("À vous de jouer : voir le README du lab")

    def autoriser(self, cout: float = 1) -> bool:
        raise NotImplementedError

    def attente(self, cout: float = 1) -> float:
        raise NotImplementedError
