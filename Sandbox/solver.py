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

    def needsInputs(self, goal:str|set):
        if isinstance(goal, set): return set(self.__representation.keys()).difference(goal)
        return set(self.__representation.keys()).difference({goal})

    def __call__(self, waardes:dict) -> float: # gaat uit van een dict: alle gegevens tot hun macht in de representation-dict, en de uitkomst is het omgekeerde
        vrij = self.degreesOfFreedom(waardes)
        if len(vrij)!=1: raise KeyError(f"{len(vrij)} vrijheidsgraden gegeven, exact 1 nodig")
        totaal:int = 1
        for currentKey in set(self.__representation.keys()).difference(vrij): totaal *= waardes[currentKey]**self.__representation[currentKey]
        return totaal**(-self.__representation[vrij.pop()])

    def __str__(self): return str(self.__representation)
    def __repr__(self): return f"SimpleEquation({str(self.__representation)})"

#----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

def chainFormulas(formulas:list[SimpleEquation], waardes:dict, goal:str) -> float:
    if goal in waardes.keys(): return waardes[goal]
    traceBack:dict = {a:0 for a in waardes.keys()}
    traceFormulas:dict = {a:-1 for a in waardes.keys()}
    traceVars:set = set(traceBack.keys())

    # voorbereiding deel 2
    changesmade:bool = True
    while goal not in traceVars and changesmade:
        changesmade = False
        for i, f in enumerate(formulas):
            dof = f.degreesOfFreedom(traceVars)
            if len(dof)==1: # zit dus automatisch nog niet in de getracede variabelen
                dof = dof.pop()
                traceBack[dof] = max({traceBack[a] for a in f.needsInputs(dof)}) + 1
                traceVars.add(dof)
                traceFormulas[dof] = i
                changesmade = True
    if not changesmade: raise ConnectionError(f"Can't calculate {goal} when given {traceVars}")

    # Padvind- en bereken-algoritme
    needed:set = {goal} # variabelen die je nodig hebt
    pad:list[int] = [] # indices van de formules
    unFound:set = {goal}
    while not needed.issubset(set(waardes.keys())):
        nieuw = unFound.pop()
        pad.append(traceFormulas[nieuw])
        needed = needed.union(formulas[traceFormulas[nieuw]].needsInputs(nieuw))
        needed.remove(nieuw)
        unFound = needed.difference(set(waardes.keys()))
    pad = pad[::-1]

    # uitvoeren pad
    uitkomsten = waardes.copy()
    for i, fi in enumerate(pad):
        print(f"Stap {i+1}: formule {fi}:")
        volgende = formulas[fi].degreesOfFreedom(uitkomsten).pop()
        uitkomsten[volgende] = formulas[fi](uitkomsten)
        print(f"{volgende} berekend: {uitkomsten[volgende]}\n")
    return uitkomsten[goal]

#----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

def main() -> None:
    snelheid = SimpleEquation({"v":1,"dt":1,"dx":-1})
    arbeid = SimpleEquation({"F":1,"dx":1,"W":-1})
    vermogen = SimpleEquation({"P":1,"W":-1,"dt":1})
    gaswet = SimpleEquation({"n":1,"R":1,"T":1,"p":-1,"V":-1})

    print(snelheid({"v":10,"dx":2}))
    print(arbeid({"F":10,"dx":5}))
    print(gaswet({"p":100_000, "V":10, "R":8.31, "T":300}))

    alles = [snelheid, arbeid, vermogen, gaswet]
    chainFormulas(alles, {"v":4, "dt":2, "F":2}, "P")
    #chainFormulas(alles, {"v":4, "dt":2, "F":2}, "p")

if __name__=="__main__": main()