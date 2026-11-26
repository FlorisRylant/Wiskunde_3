# maakt van een integer een superscript. Kan alle gehele getallen verwerken, instelbaar of tot de eende wordt weergegeven
def superscript(n, skipOnes=True):
    if not isinstance(n, int): raise TypeError(f"Cannot superscript {type(n)} type")
    if n==1 and skipOnes: return ""
    out = ""
    for c in str(n):
        if c == "-": out += "⁻"
        else: out += "⁰¹²³⁴⁵⁶⁷⁸⁹"[int(c)]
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

def tests():
    print(superscript(-1203))
    print(formattedFactorization({'kg':1,'m':1,'s':-2}))
    print(formattedFactorization({'kg':1,'m':1,'s':-2, 'K':0}, True))
    print(formattedFactorization({'s':-2, 'K':0}, True))
    return True

if __name__ == "__main__":
    tests()