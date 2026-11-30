from formatter import *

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

    # bewerkingen
    def __eq__(self, other): return (self.short == other.short) and (self.baseUnits == other.baseUnits)

    def __add__(self, other):
        if self == other: return self
        if self.baseUnits == other.baseUnits: return self
        raise TypeError(f"Can't add {self.short} and {other.short}, mismatching units")

    def __sub__(self, other): return self + other
    def __mul__(self, other): return Unit(self.short+other.short, tuple([self[i] + other[i] for i in range(7)]))
    def __truediv__(self, other): return Unit(self.short+other.short+superscript(-1), tuple([self[i] - other[i] for i in range(7)]))



def tests():
    print(f"Testing units.py at {__file__}")

    newton = Unit("N")
    newton.define((-2, 1, 1, 0,0,0,0))
    print(newton)
    second = Unit("s", (1, 0, 0, 0,0,0,0))

    print(repr(newton + newton))
    print(repr(newton * second))
    print(repr(second/second))
    print(repr(second/newton))


if __name__=="__main__": tests()