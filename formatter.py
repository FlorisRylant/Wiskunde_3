def superscript(n):
    if not isinstance(n, int): raise TypeError(f"Cannot superscript {type(n)} type")
    out = ""
    for c in str(n):
        if c == "-": out += "⁻"
        else: out += "⁰¹²³⁴⁵⁶⁷⁸⁹"[int(c)]
    return out

def tests():
    print(superscript(-103))
    return True

if __name__ == "__main__":
    tests()