class SimpleEquation:
    def __init__(self, powers:dict):
        self.representation = powers # bijvoorbeeld: v = dx/dt -> v^1*dt^1*dx^-1 (=1 is impliciet)

    def __call__(self, waardes:dict) -> float:
        ontbrekend = set(self.representation.keys()).difference(set(waardes.keys()))
        print(ontbrekend)
        if len(ontbrekend) != 1: raise KeyError(f"{len(ontbrekend)} vrijheidsgraden gegeven, exact 1 nodig")
        totaal = 1
        for currentKey in waardes.keys():
            totaal *= waardes[currentKey]**self.representation[currentKey]
            print(f"Totaal: {totaal:5} maal {waardes[currentKey]:5} tot de {self.representation[currentKey]}e macht ({currentKey})")
        teVinden = ontbrekend.pop()
        return totaal**(-self.representation[teVinden])



def main() -> None:
    snelheid = SimpleEquation({"v":1,"dt":1,"dx":-1})
    print(snelheid({"v":10,"dx":2}))

if __name__=="__main__": main()