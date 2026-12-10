from formatter import *
from units import Unit, readUnitData

# ----------------------------------------------------------------------------------------------------------------------------------------------------
class Quantity:
    def __init__(self, name:str, symbol:str, unit:Unit, linkedTo:str=""): # linkedTo = object waar het bijhoort (bv. v_auto en v_fietser)
        self.symbol = symbol # nog support maken voor meerdere symbolen
        self.unit = unit     # meerdere eenheden
        self.name = name
        self.linkedTo = linkedTo

    def __str__(self): return f"{self.name} ({self.symbol}{'_' if self.linkedTo!='' else ''}{self.linkedTo})"
    def __repr__(self): return f"Quantity: {self.symbol} with unit {self.unit.short}"

    def __eq__(self, other): return repr(self)==repr(other)

# Value-class zit in formatter.py

# ----------------------------------------------------------------------------------------------------------------------------------------------------

class Function: # steeds één operator met meerdere argumenten => boomstructuur van berekening
    def __init__(self, operator, *args):
        self.operator = operator
        self.args = args

    def __repr__(self): return f"{self.operator.symbol}({', '.join([str(i) for i in self.args])})"
    def __str__(self): return self.operator.format(*self.args)
    def __call__(self): return self.operator(*self.args)


class Operator:
    def __init__(self, symbol, formatted, precedence, formula):
        self.symbol = symbol
        self.formatted = formatted
        self.precedence = precedence # lager = later in de volgorde van bewerkingen
        self.formula = formula

    def __repr__(self): return f"Operator: {self.symbol}, precedence {self.precedence}"
    def __str__(self): return {self.symbol}
    def format(self, *args): return self.formatted.format(*args)
    def __call__(self, *args): return self.formula(*tuple([i() for i in args]))
# ----------------------------------------------------------------------------------------------------------------------------------------------------


def main():
    print(f"Running EES2 at {__file__}")

    newton = Unit("N")
    newton.define((-2, 1, 1, 0,0,0,0))
    print(newton)

    second = Unit("s", (1, 0, 0, 0,0,0,0))

    time = Quantity("time", "t", second, "absolute")
    print(time)
    print(repr(time), time==time)

    addition = Operator("+", "({} + {})",1, lambda i1, i2: i1+i2)
    subtraction = Operator("-", "({} - {})",1,lambda i1, i2: i1 + i2*(-1))
    multiplication = Operator("*", "({} * {})",2, lambda i1, i2: i1*i2)
    division = Operator("/", "({} / {})",2, lambda i1, i2: i1*(i2**(-1)))
    a = Value("T", "1", 12, 2)
    b = Value("T", "2", 10, 0)
    plusTotaal = Function(addition, a, b)
    minTotaal = Function(subtraction, a, b)
    maalTotaal = Function(multiplication, a, b)
    deelTotaal = Function(division, a, b)
    for totaal in [plusTotaal, minTotaal, maalTotaal, deelTotaal]:
        print(str(totaal), end=" = ")
        print(totaal())

    print(repr(newton + newton))
    print(repr(newton * second))
    print(repr(second/second))
    print(repr(second/newton))

if __name__ == "__main__":
    main()