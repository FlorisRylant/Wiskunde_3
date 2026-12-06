from EES2 import Quantity, Unit
from formatter import Value

# ----------------------------------------------------------------------------------------------------------------------------------------------------
stepQuantity = Quantity("step marker", "step", Unit("/"), "system")

class System:
    def __init__(self, name:str, description:str="") -> None: # nog een setupfase: elk systeem heeft step-grootheid?
        self.name = name
        self.description = description
        self.trackedVars:list[Quantity] = [stepQuantity] # stepgrootheid geeft stapmarkeringen weer
        self.scenes:list[list[Quantity]] = [] # scenes (scene = lijst grootheden)
        self.constraints:list[Constraint] = [] # voorwaarden -> via constraints worden waarden doorgegeven
        self.sequence:list[int] = [] # de volgorde van de scenes

    def __repr__(self) -> str: return f"System: {self.name}, {len(self.scenes)} scenes"

    def getVar(self, varToTrack:Quantity) -> int: # geeft de index van de gezochte grootheid in de tracked-lijst
        for i, v in self.trackedVars:
            if v==varToTrack: return i

    def newScene(self, identifier:str="$$") -> None: # voegt een scenemarkering toe aan de lijst
        if identifier=="$$": self.scenes.append(str(len(self.scenes)+1))
        else: self.scenes.append(identifier)

    def sortScenes(self, identifier:Quantity, descends=False):
        i = self.getVar(identifier)
        self.sequence = list(range(len(self.scenes))).sort(key=lambda j: self.scenes[j][i], descending=descends)

    def addTrackedVar(self, newVar:Quantity):
        self.trackedVars.append(newVar)

# ----------------------------------------------------------------------------------------------------------------------------------------------------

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

# ----------------------------------------------------------------------------------------------------------------------------------------------------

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

# ----------------------------------------------------------------------------------------------------------------------------------------------------

def testing():
    print(f"Running systems.py at {__file__}")

if __name__=="__main__":
    testing()