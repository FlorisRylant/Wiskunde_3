from EES2 import Quantity
from scenes import Scene

class Interval:
    def __init__(self, low:Scene, up:Scene, includeLow: bool, includeUp:bool, axis:Quantity):  # onder- en bovengrens (scene), grenzen included, as om op te sorteren (bv T_water)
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

    def __contains__(self, item:Scene):
        if self.low[self.axis] < item[self.axis] < self.up[self.axis]: return True
        if self.includeLow and self.low[self.axis] == item[self.axis]: return True
        if self.includeUp and self.up[self.axis] == item[self.axis]: return True


def testing():
    print(f"Running intervallen.py at {__file__}")

if __name__=="__main__": testing()