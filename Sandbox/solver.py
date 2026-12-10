class SimpleEquation:
    def __init__(self, powers:dict):
        self.representation = powers # bijvoorbeeld: v = dx/dt -> v^1*dt^1*dx^-1 (=1 is impliciet)

    def degreesOfFreedom(self, waardes:dict|tuple|list|set):
        gegevens:set = set()
        if isinstance(waardes, dict): gegevens = set(waardes.keys())
        elif isinstance(waardes, set): gegevens = waardes.copy()
        else: gegevens = set(waardes)
        return set(self.representation.keys()).difference(gegevens)

    def __call__(self, waardes:dict) -> float:
        vrij = self.degreesOfFreedom(waardes)
        if len(vrij)!=1: raise KeyError(f"{len(vrij)} vrijheidsgraden gegeven, exact 1 nodig")
        totaal:int = 1
        for currentKey in waardes.keys():
            totaal *= waardes[currentKey]**self.representation[currentKey]
        teVinden:set = vrij.pop()
        return totaal**(-self.representation[teVinden])


def main() -> None:
    snelheid = SimpleEquation({"v":1,"dt":1,"dx":-1})
    arbeid = SimpleEquation({"F":1,"dx":1,"W":-1})
    gaswet = SimpleEquation({"n":1,"R":1,"T":1,"p":-1,"V":-1})

    print(snelheid({"v":10,"dx":2}))
    print(arbeid({"F":10,"dx":5}))
    print(gaswet({"p":100_000, "V":10, "R":8.31, "T":300}))

if __name__=="__main__": main()