from EES2 import Quantity
from formatter import Value

class System:
    def __init__(self, name:str, trackedVars:list[Quantity]):
        self.name = name
        self.trackedVars = trackedVars
        self.scenes:list[str] = [] # namen van de scenes
        self.constraints:list[Constraint] = [] # voorwaarden -> via constraints worden waarden doorgegeven

    def __repr__(self): return f"System: {self.name}, {len(self.scenes)} scenes"


class Interval:
    def __init__(self, low:str, up:str, includeLow: bool, includeUp:bool, axis:Quantity):  # onder- en bovengrens (scene), grenzen included, as om op te sorteren (bv T_water)
        self.low = low
        self.up = up
        self.includeLow = includeLow
        self.includeUp = includeUp
        self.axis = axis

    def __str__(self):
        out = "[" if self.includeLow else "]"
        out += str(self.low) + "; " + str(self.up)
        out += "]" if self.includeUp else "["
        return out

    def __contains__(self, item:str):
        if self.low[self.axis] < item[self.axis] < self.up[self.axis]: return True
        if self.includeLow and self.low[self.axis] == item[self.axis]: return True
        if self.includeUp and self.up[self.axis] == item[self.axis]: return True


class Constraint:
    """ 
    Zet een variabele vast op een interval of punt (heel begrensd interval) dmv een constraint:
    - waardeconstraint: vastgezet op 1 specifieke waarde
    - afgeleideconstraint: hoeveelste afgeleide waardeconstrainen ~ waardeconstraint?
    Structuur: Unit < Quantity < Scene < Interval < Constraint
    => Scene-objects vervangen door 1 System-object? Toch op elke markering dezelfde getrackte variabelen
    """
    def __init__(self, varID:int, interval:Interval, value, constraintType:str="value"):
        self.varID = varID
        self.interval = interval
        self.type = constraintType # bv verandering, waarde
        self.value = value # verandering = 0, waarde = 10, ...


def testing():
    print(f"Running scenes.py at {__file__}")

if __name__=="__main__":
    testing()