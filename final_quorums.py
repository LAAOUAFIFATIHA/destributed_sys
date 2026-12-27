from quorums import Indisponible, Stockage

class StockageRepare(Stockage):
    def lire(self, cle, r):
        actives = self.en_service()
        if len(actives) < r:
            raise Indisponible(f"lecture : {len(actives)} répliques < R = {r}")
        lues = actives[len(actives) - r:]  # les R dernières
        version, valeur = max((rep.lire(cle) for rep in lues), key=lambda vv: vv[0])
        for rep in lues:                   # réparation des répliques en retard
            rep.appliquer(cle, version, valeur)
        return valeur

    def a_jour(self, cle):
        return sum(1 for rep in self.repliques if rep.lire(cle)[0] == self.version)

if __name__ == "__main__":
    print("N, W, R   à jour avant   valeur lue   à jour après")
    for n, w, r in ((3, 2, 2), (5, 3, 3), (3, 1, 1)):
        s = StockageRepare(n)
        s.ecrire("places", 5, w)
        s.propager()
        s.ecrire("places", 4, w)
        avant = s.a_jour("places")
        valeur = s.lire("places", r)
        apres = s.a_jour("places")
        print(f"{n}, {w}, {r} {avant:>14} {valeur:>12} {apres:>14}")
