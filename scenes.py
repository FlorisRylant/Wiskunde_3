from EES2 import Quantity
from formatter import Value
from intervallen import Interval

class Constraint:
    """ 
    Zet een variabele vast op een interval of punt (heel begrensd interval) dmv een constraint:
    - waardeconstraint: vastgezet op 1 specifieke waarde
    - afgeleideconstraint: hoeveelste afgeleide waardeconstrainen ~ waardeconstraint?
    """
    def __init__(self, varID:int, interval:Interval, value, constraintType:str="value"):
        self.varID = varID
        self.interval = interval
        self.type = constraintType # bv verandering, waarde
        self.value = value # verandering = 0, waarde = 10, ...
        

class Scene:
    def __init__(self, id:int, trackedVars:list[Quantity]):
        self.ID = id
        self.vars = trackedVars


def testing():
    print(f"Running scenes.py at {__file__}")

if __name__=="__main__":
    testing()