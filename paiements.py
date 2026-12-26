import math
from abc import ABC, abstractmethod


class Paiement(ABC):
    def __init__(self, montant):
        montant = float(montant)
        if not math.isfinite(montant) or montant <= 0:
            raise ValueError("Le montant doit être un nombre positif.")
        self._montant = montant

    @property
    def montant(self):
        return self._montant

    @abstractmethod
    def payer(self):
        """Retourne un message de confirmation."""


def luhn_valide(numero):
    total = 0
    for position, caractere in enumerate(reversed(numero)):
        chiffre = int(caractere)
        if position % 2 == 1:  # un chiffre sur deux est doublé
            chiffre *= 2
            if chiffre > 9:
                chiffre -= 9
        total += chiffre
    return total % 10 == 0


class CarteBancaire(Paiement):
    def __init__(self, montant, numero, cvv):
        super().__init__(montant)
        numero = numero.replace(" ", "")
        if not (numero.isdecimal() and 13 <= len(numero) <= 19
                and luhn_valide(numero)):
            raise ValueError("Numéro de carte invalide.")
        if not (cvv.isdecimal() and len(cvv) in (3, 4)):
            raise ValueError("CVV invalide.")
        self._numero = numero
        self._cvv = cvv

    def payer(self):
        return (f"Carte bancaire : {self.montant:.2f} € payés avec la carte "
                f"**** {self._numero[-4:]}")


class PayPal(Paiement):
    def __init__(self, montant, email, token):
        super().__init__(montant)
        nom, _, domaine = email.partition("@")
        if not nom or "." not in domaine:
            raise ValueError("Adresse e-mail invalide.")
        if not token:
            raise ValueError("Token manquant.")
        self._email = email
        self._token = token

    def payer(self):
        return f"PayPal : {self.montant:.2f} € payés par {self._email}"


class Crypto(Paiement):
    RESEAUX = ("BTC", "ETH")

    def __init__(self, montant, wallet_id, reseau):
        super().__init__(montant)
        reseau = reseau.upper()
        if not wallet_id:
            raise ValueError("Identifiant de portefeuille manquant.")
        if reseau not in self.RESEAUX:
            raise ValueError(f"Réseau non pris en charge : {reseau}")
        self._wallet_id = wallet_id
        self._reseau = reseau

    def payer(self):
        return (f"Crypto ({self._reseau}) : {self.montant:.2f} € payés depuis "
                f"le portefeuille {self._wallet_id}")


def traiter_paiements(liste):
    for paiement in liste:
        print(paiement.payer())


if __name__ == "__main__":
    # Données fictives (numéros de carte de test)
    paiements = [
        CarteBancaire(49.99, "4242 4242 4242 4242", "123"),
        PayPal(20, "ali@example.com", "token-demo-1"),
        Crypto(150, "wallet-btc-001", "BTC"),
        CarteBancaire(15.5, "4111 1111 1111 1111", "456"),
        PayPal(80, "sara@example.com", "token-demo-2"),
        Crypto(300, "wallet-eth-002", "ETH"),
    ]
    traiter_paiements(paiements)
