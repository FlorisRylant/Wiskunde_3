from EES2 import Quantity
from formatter import Value
from intervals import Interval

class Scene:
    def __init__(self, id:int, trackedVars:list[Quantity]):
        self.ID = id
        self.vars = trackedVars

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