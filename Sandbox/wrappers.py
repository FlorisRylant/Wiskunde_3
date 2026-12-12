from time import time, sleep

def logging(func): # print een log van de functie, keyword "logDepth" om te zeggen hoeveel functies diep hij moet gaan
    def wrapper(*args, **kwargs):
        if kwargs.get("logDepth", 0)!=0:
            kwargs["logDepth"] = kwargs["logDepth"]-1
            if kwargs["logDepth"]==0: del kwargs["logDepth"]
            print(f"Running {func.__str__().split(' ')[1]} with arguments {args}, keyword arguments {kwargs}")
        return func(*args, **{a:kwargs[a] for a in kwargs})
    return wrapper

def timer(func):
    def wrapper(*args, **kwargs):
        t1 = time()
        out = func(*args, **kwargs)
        print(f"Time: {1000*(time()-t1):.2f} ms")
        return out
    return wrapper

#----------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# checkers
def checkInputs(func, typ):
    def wrapper(*args, **kwargs):
        if not min([isinstance(a, typ) for a in args]) or not min([isinstance(a, typ) for a in kwargs.values()]): raise TypeError(f"Expected {typ}, got {args} and {kwargs}")
        return func(*args, **kwargs)
    return wrapper


def integerInputs(func): return checkInputs(func, int)
def floatInputs(func): return checkInputs(func, float)
def strInputs(func): return checkInputs(func, str)
def setInputs(func): return checkInputs(func, set)


#----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

@timer
def f1(*args, **kwargs):
    print("Testfunction:")
    print(args)
    print(kwargs)
    f2(*args, **kwargs)
    for i in range(100000):
        i = i*i%200

@integerInputs
def f2(*args, **kwargs):
    print("reached f2!")

@logging
def main():
    for _ in range(10):
        f1(3, 4, baseCase=3, logDepth=-1)
        sleep(0.1)

if __name__ == "__main__": main(logDepth=1)