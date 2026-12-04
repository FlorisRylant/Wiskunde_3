# maakt van een integer een superscript. Kan alle gehele getallen verwerken, instelbaar of tot de eende wordt weergegeven
def superscript(n, skipOnes=True):
    if not isinstance(n, int): raise TypeError(f"Cannot superscript {type(n)} type")
    if n==1 and skipOnes: return ""
    out = ""
    for c in str(n):
        if c == "-": out += chr(8315)
        elif 1 <= int(c) <= 3: out += chr([185, 178, 179][int(c)-1])
        else: out += chr(int(c)+8304)
    return out

# maakt van een dict met {grondtal: exponent}-paren een lange weergave
def formattedFactorization(factors, rational=True, skipZeros=True, skipOnes=True):
    if not isinstance(factors, dict): raise TypeError(f"Expected dict, got {type(factors)}")
    out = ""
    if rational: # mooie vorm (B^3C/A^2)
        passedBar = False # om te kijken of de breukstreep gepasseerd is
        for k in sorted(factors, key=lambda k: factors[k], reverse=True):
            if factors[k]>0: out += k + superscript(factors[k], skipOnes) # 1 moet niet gecheckt worden, dat doet superscript al
            elif factors[k]==0:
                if not skipZeros: out += k + superscript(0)
                if out=="": out += "1" # om "/A" te voorkomen
            elif factors[k]<0: # 1 wederom al afgehandeld
                if not passedBar:
                    passedBar = True
                    out += "/"
                out += k + superscript(-factors[k], skipOnes)
    else: # ruwe vorm (A^-2B^3C^1)
        for k in factors:
            if factors[k]==0 and skipZeros: continue
            out += k + superscript(factors[k], skipOnes)
    if out=="": out = "1" # om lege strings te voorkomen
    return out


# voor (vormgegeven) waarden
class Value:
    def __init__(self, symbol, subscript="", val=0, order=0):
        self.symbol = symbol
        self.subscript = subscript
        self.val = str(val)
        self.order = order # tienmacht

    def __str__(self): return f"{self.val}x10{superscript(self.order)}"
    def __repr__(self): return f"{self.symbol}_{self.subscript}: value {self.val}, order {self.order}"

    def getSD(self): # kan ook met get-setattribute?
        return len(str(self.val).replace(".", "").lstrip("-").lstrip("0"))
    def increaseSD(self, destSD, oldSD=0): # past beduidende cijfers (SD) aan en retourneert de nieuwe waarde
        if oldSD==0: oldSD = self.getSD()
        if oldSD == destSD: return self.val # als het aantal SD al correct is verandert er niets
        if destSD < oldSD: raise OverflowError(f"Can only increase significant digits, tried to decrease {oldSD} to {destSD}")
        for i in range(destSD - oldSD):
            if i==0 and ("." not in self.val): self.val += "."
            self.val += "0"
        return self.val

    # past de tienmacht aan => kan alleen naar hogere macht met keepSD aan want anders krijgen de beduidende cijfers problemen
    def rescaled(self, destOrder, keepSD=False):
        newval = str(float(self.val) * (10**(self.order-destOrder)))
        self.val = newval
        if keepSD: self.increaseSD(self.getSD())
        self.order = destOrder
        return str(self)

    def __call__(self, *args): return float(self.val) * 10**self.order # geeft gewoon de numerieke waarde, beduidende cijfers moet apart.


def tests():
    print(f"Running formatter.py at {__file__}")

    print(superscript(-1203))
    print(formattedFactorization({'kg':1,'m':1,'s':-2}))
    print(formattedFactorization({'kg':1,'m':1,'s':-2, 'K':0}, True))
    print(formattedFactorization({'s':-2, 'K':0}, True))
    num1 = Value("F", "", 12, 3)
    print(num1)
    num1.rescaled(6, True)
    print(num1)
    return True

if __name__ == "__main__":
    tests()