"""Référence : remplissage paresseux calculé à chaque appel, horloge monotone injectée."""
import time


class SeauDeJetons:
    def __init__(self, capacite: float, debit: float, horloge=time.monotonic):
        if capacite <= 0 or debit <= 0:
            raise ValueError("capacité et débit doivent être positifs")
        self.capacite, self.debit, self._horloge = float(capacite), float(debit), horloge
        self._jetons, self._dernier = float(capacite), horloge()

    def _remplir(self) -> None:
        maintenant = self._horloge()
        ecoule = max(0.0, maintenant - self._dernier)          # une horloge ne recule pas, mais on se protège
        self._jetons = min(self.capacite, self._jetons + ecoule * self.debit)
        self._dernier = maintenant

    def _verifier(self, cout: float) -> None:
        if cout <= 0 or cout > self.capacite:
            raise ValueError("le coût doit être positif et ne pas dépasser la capacité")

    def autoriser(self, cout: float = 1) -> bool:
        self._verifier(cout)
        self._remplir()
        if self._jetons + 1e-12 >= cout:
            self._jetons -= cout
            return True
        return False

    def attente(self, cout: float = 1) -> float:
        self._verifier(cout)
        self._remplir()
        manque = cout - self._jetons
        return 0.0 if manque <= 1e-12 else manque / self.debit
