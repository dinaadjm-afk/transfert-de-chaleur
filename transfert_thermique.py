class TransfertThermique:
    def __init__(self, e, S, lam, T1, T2):
        self.e = e
        self.S = S
        self.lam = lam
        self.T1 = T1
        self.T2 = T2

    def calculer_flux(self):
        return self.lam * (self.T1 - self.T2) / self.e

    def calculer_puissance(self):
        return self.calculer_flux() * self.S

    def calculer_temperature(self):
        return (self.T1 + self.T2) / 2

    def afficher(self):
        print("Épaisseur :", self.e, "m")
        print("Surface :", self.S, "m²")
        print("Conductivité :", self.lam, "W/(m.K)")
        print("Température chaude :", self.T1, "°C")
        print("Température froide :", self.T2, "°C")
        print("Flux :", round(self.calculer_flux(), 2), "W/m²")
        print("Puissance :", round(self.calculer_puissance(), 2), "W")
        print("Température au milieu :", round(self.calculer_temperature(), 2), "°C")


def main():
    e = float(input("Épaisseur (m) : "))
    S = float(input("Surface (m²) : "))
    lam = float(input("Conductivité (W/(m.K)) : "))
    T1 = float(input("Température chaude (°C) : "))
    T2 = float(input("Température froide (°C) : "))

    m = TransfertThermique(e, S, lam, T1, T2)
    print("Transfert thermique par conduction")
    m.afficher()


main()
