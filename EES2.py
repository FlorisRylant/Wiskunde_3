from formatter import *

# ----------------------------------------------------------------------------------------------------------------------------------------------------
class Unit:
    BASE_UNITS = ("s", "m", "kg", "A", "K", "mol", "cd")
    # short = korte naam (bv J), baseUnits = tuple met 7 basismachten (s, m, kg, A, K, mol, cd)
    def __init__(self, shrt, base_units=(0,0,0,0,0,0,0)):
        self.short = shrt
        if not isinstance(base_units, tuple): raise TypeError(f"Expected 7-tuple, got {type(base_units)}")
        elif len(base_units)==7: self.baseUnits = base_units
        else: raise IndexError(f"Expected 7 arguments, received {len(base_units)}")

    # setitem en getitem om componenten van de basiseenheden aan te passen
    def __setitem__(self, key, value):
        if not  (isinstance(key, int) and 0 <= key <= 7): raise KeyError(f"Base unit with index {key} does not exist (valid range: 0-6)")
        elif not (isinstance(value, int) or isinstance(value, float)): raise ValueError(f"{value} is not a valid value for a base exponent")
        else: self.baseUnits[key] = value

    def __getitem__(self, key):
        if not  (isinstance(key, int) and 0 <= key <= 7): raise KeyError(f"Base unit with index {key} does not exist (valid range: 0-6)")
        else: return self.baseUnits[key]

    # define om de hele basis tegelijk te updaten
    def define(self, base_units):
        if not isinstance(base_units, tuple): raise TypeError(f"Expected 7-tuple, got {type(base_units)}")
        elif len(base_units)==7: self.baseUnits = base_units
        else: raise IndexError(f"Expected 7 arguments, received {len(base_units)}")

    # outputs
    def baseRepresentation(self): return {self.BASE_UNITS[i]: self.baseUnits[i] for i in range(7)}
    def __repr__(self): return f"Unit(short: {self.short}, exponents: {self.baseUnits} )"
    def __str__(self): return f"Unit:\n    Short name: {self.short}\n    Exponents: {formattedFactorization(self.baseRepresentation())}\n"
# ----------------------------------------------------------------------------------------------------------------------------------------------------



# ----------------------------------------------------------------------------------------------------------------------------------------------------
class Quantity:
    def __init__(self, name, symbol, unit):
        self.symbol = symbol # nog support maken voor meerdere symbolen
        self.unit = unit     # meerdere eenheden
        self.name = name

    def __str__(self): return f"{self.name} ({self.symbol})"
    def __repr__(self): return f"Quantity: {self.symbol} with unit {self.unit.short}"

# Value-class zit in formatter.py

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

    second = Unit("s", (0, 0, 1, 0,0,0,0))

    time = Quantity("time", "t", second)
    print(time)
    print(repr(time))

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

if __name__ == "__main__":
    main()