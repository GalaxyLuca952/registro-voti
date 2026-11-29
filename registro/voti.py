def esito(voti):
    """Restituisce 'Promosso' se la media è almeno 6, altrimenti 'Insufficiente'."""
    if len(voti) == 0:
        raise ValueError("La lista dei voti è vuota")
    media = sum(voti) / len(voti)
    if media >= 6:
        return "Promosso"
    return "Insufficiente"


def voto_massimo(voti):
    """Restituisce il voto più alto. ValueError se la lista è vuota."""
    if len(voti) == 0:
        raise ValueError("La lista dei voti è vuota")
    return max(voti)


def voto_minimo(voti):
    """Restituisce il voto più basso. ValueError se la lista è vuota."""
    if len(voti) == 0:
        raise ValueError("La lista dei voti è vuota")
    return min(voti)
