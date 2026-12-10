#class BaseEquation:
#    def __init__(self, powers:dict):
#        self.representation = powers
#
#    def __str__(self):
#        out = ""
#        for k in self.representation.keys(): out += k + "^" + str(self.representation[k]) + " * "
#        return out[:-3] + " = 1"
#
#    def __repr__(self): return f"BaseEquation({self.representation})"


class SimpleEquation:
    def __init__(self, powers:dict):
        self.representation = powers # bijvoorbeeld: v = dx/dt -> v^1*dt^1*dx^-1 (=1 is impliciet)

    def __call__(self, waardes:dict) -> float:
        ontbrekend = set(self.representation.keys()).difference(set(waardes.keys()))
        if len(ontbrekend) != 1: raise KeyError(f"{len(ontbrekend)} vrijheidsgraden gegeven, exact 1 nodig")
        totaal = 1
        for currentKey in waardes.keys():
            totaal *= waardes[currentKey]**self.representation[currentKey]
        teVinden = ontbrekend.pop()
        return totaal**(-self.representation[teVinden])



def main() -> None:
    snelheid = SimpleEquation({"v":1,"dt":1,"dx":-1})
    arbeid = SimpleEquation({"F":1,"dx":1,"W":-1})
    gaswet = SimpleEquation({"n":1,"R":1,"T":1,"p":-1,"V":-1})

    snelheidBerekenen = SimpleEquation(snelheid)
    print(snelheidBerekenen({"v":10,"dx":2}))

if __name__=="__main__": main()