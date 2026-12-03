def rootApproach(x, decimalsToGo, cursor):
    if decimalsToGo==0: return 0
    n = 9
    while (10*cursor+n)*n > x: n -= 1
    return n + 0.1*rootApproach(100*(x - (10*cursor+n)*n), decimalsToGo-1, cursor+2*n)  

def testing():
    print(f"Running root_approach.py at {__file__}")

    print(rootApproach(1201, 6, 0))

if __name__=="__main__": testing()