"""Module de calculatrice simple."""


def add(a, b):
    """Retourne la somme de a et b."""
    return a + b


def subtract(a, b):
    """Retourne la différence de a et b."""
    return a - b


def multiply(a, b):
    """Retourne le produit de a et b."""
    return a * b


def divide(a, b):
    """Retourne le quotient de a par b.

    Lève ValueError si b vaut zéro.
    """
    if b == 0:
        raise ValueError("Division par zéro")
    return a / b
