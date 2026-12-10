#----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

class SimpleEquation:
    """
    SimpleEquation: klasse gedefinieerd door een vergelijking:
        - __representation: de formule. Momenteel is de call-functie volledig afgestemd op een dict met machten bij elke grootheid als formule (=1)
        - degreesOfFreedom(): de onbepaalde grootheden bij de gegeven grootheden
        - call(): berekent de waarde van de laatste onbekende bij een gegevensdict -> aanpassen bij andere formulerepresentation
        - str() en repr() sturen door naar de formule
    """
    def __init__(self, represented):
        self.__representation = represented # bijvoorbeeld: v = dx/dt -> v^1*dt^1*dx^-1 (=1 is impliciet)

    def degreesOfFreedom(self, waardes:dict|tuple|list|set):
        if isinstance(waardes, dict): gegevens = set(waardes.keys())    # keys zijn grootheden
        elif isinstance(waardes, set): gegevens = waardes.copy()        # grootheden rechtstreeks gegeven
        else: gegevens = set(waardes)                                   # grootheden gegeven in list of tuple
        return set(self.__representation.keys()).difference(gegevens)

    def __call__(self, waardes:dict) -> float: # gaat uit van een dict: alle gegevens tot hun macht in de representation-dict, en de uitkomst is het omgekeerde
        vrij = self.degreesOfFreedom(waardes)
        if len(vrij)!=1: raise KeyError(f"{len(vrij)} vrijheidsgraden gegeven, exact 1 nodig")
        totaal:int = 1
        for currentKey in waardes.keys(): totaal *= waardes[currentKey]**self.__representation[currentKey]
        return totaal**(-self.__representation[vrij.pop()])

    def __str__(self): return str(self.__representation)
    def __repr__(self): return f"SimpleEquation({str(self.__representation)})"

#----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

def main() -> None:
    snelheid = SimpleEquation({"v":1,"dt":1,"dx":-1})
    arbeid = SimpleEquation({"F":1,"dx":1,"W":-1})
    gaswet = SimpleEquation({"n":1,"R":1,"T":1,"p":-1,"V":-1})

    print(snelheid({"v":10,"dx":2}))
    print(arbeid({"F":10,"dx":5}))
    print(gaswet({"p":100_000, "V":10, "R":8.31, "T":300}))

if __name__=="__main__": main()