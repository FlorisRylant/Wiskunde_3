def approachDerivative(f, x, precision=2):
    h = 0.1
    oldSlope = 0
    newSlope = 10
    n = 1
    while abs(oldSlope-newSlope) > 10**(-precision):
        n += 1
        oldSlope = newSlope
        newSlope = (f(x+h) - f(x))/h
        h /= 10
    print(f"{n} iteraties nodig")
    return round(newSlope, precision)

def approachZeros(f, interval=[-10000, 10000]):
    pass


def f1(x): return x**3-23*x+6

if __name__=="__main__":
    print(approachDerivative(f1, 0, 15))