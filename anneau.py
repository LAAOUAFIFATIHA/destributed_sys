def tour(type_message, initiateur, en_service, n):
    """Fait circuler un message sur l'anneau jusqu'au retour à l'initiateur."""
    messages = []
    vus = [initiateur]
    expediteur = initiateur
    cible = initiateur % n + 1
    while True:
        messages.append((type_message, expediteur, cible))
        if cible == initiateur:
            return vus, messages
        if cible in en_service:   # il reçoit le message et le transmettra
            vus.append(cible)
            expediteur = cible
        cible = cible % n + 1     # en panne : l'expéditeur essaie le suivant

def election_anneau(initiateur, en_service, n):
    """Renvoie (leader, liste des messages (type, de, vers))."""
    vus, messages = tour("ELECTION", initiateur, en_service, n)
    leader = max(vus)
    _, suite = tour("COORDINATEUR", initiateur, en_service, n)
    return leader, messages + suite

if __name__ == "__main__":
    leader, msgs = election_anneau(2, {1, 2, 3, 4}, 5)
    print(f"Scénario 1 : leader {leader}, {len(msgs)} messages")
    leader, msgs = election_anneau(4, {1, 2, 3, 4, 5}, 6)
    print(f"Scénario 2 : leader {leader}, {len(msgs)} messages")
    for m in msgs:
        print("  ", *m)
    print("\n  n  meilleur cas  pire cas")
    for n in (5, 10, 20):
        en_service = set(range(1, n))
        _, meilleur = election_anneau(n - 1, en_service, n)
        _, pire = election_anneau(1, en_service, n)
        print(f"{n:>3} {len(meilleur):>12} {len(pire):>8}")
