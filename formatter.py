def superscript(n, skipOnes=True):
    if not isinstance(n, int): raise TypeError(f"Cannot superscript {type(n)} type")
    if n==1 and skipOnes: return ""
    out = ""
    for c in str(n):
        if c == "-": out += "⁻"
        else: out += "⁰¹²³⁴⁵⁶⁷⁸⁹"[int(c)]
    return out

def formattedFactorization(factors, rational=False, skipZeros=True, skipOnes=True):
    if not isinstance(factors, dict): raise TypeError(f"Expected dict, got {type(factors)}")
    out = ""
    if rational:
        passedBar = False
        for k in sorted(factors, key=lambda k: factors[k], reverse=True):
            if factors[k]>0: out += k + superscript(factors[k], skipOnes)
            elif factors[k]==0:
                if not skipZeros: out += k + superscript(0)
                if out=="": out += "1"
            elif factors[k]<0:
                if not passedBar:
                    passedBar = True
                    out += "/"
                out += k + superscript(-factors[k], skipOnes)
    else:
        for k in factors:
            if factors[k]==0 and skipZeros: continue
            out += k + superscript(factors[k], skipOnes)
    if out=="": out = "1"
    return out

def tests():
    print(superscript(-1203))
    print(formattedFactorization({'kg':1,'m':1,'s':-2}))
    print(formattedFactorization({'kg':1,'m':1,'s':-2, 'K':0}, True))
    print(formattedFactorization({'s':-2, 'K':0}, True))
    return True

if __name__ == "__main__":
    tests()