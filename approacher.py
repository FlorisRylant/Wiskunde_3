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

def approachIntegral(f, interval, n=100):
    dx = (interval[1]-interval[0])/(n-1)
    out = 0
    for i in range(n):
        out += f(interval[0]+dx*i)*dx
    return out

def approachZeros(f, interval=[-10000, 10000]):
    pass

def approachPolyZeros(coefficients):
    n = len(coefficients) - 1
    if n==1: return [-coefficients[0]/coefficients[1]]
    derivative = [(i+1)*coefficients[i+1] for i in range(n)]
    extrema = approachPolyZeros(derivative)
    zeros = []
    for i in range(n):
        if i == 0: zeros.append(extrema[0] -1)
        elif i == n-1   : zeros.append(extrema[-1]+1)
        else: zeros.append((extrema[i] + extrema[i+1])/2)
    print(zeros)
    return zeros

def f1(x): return x**3-23*x+6

if __name__=="__main__":
    #print(approachPolyZeros([6, -23, 0, 1]))
    print(approachDerivative(f1, 0, 15))
    print(approachIntegral(f1, [0, 5]))