def logFirstLevel(func): # print een log van de functie, keyword "logDepth" om te zeggen hoeveel functies diep hij moet gaan
    def wrapper(*args, **kwargs):
        if kwargs.get("logDepth", 0)!=0:
            kwargs["logDepth"] = kwargs["logDepth"]-1
            if kwargs["logDepth"]==0: del kwargs["logDepth"]
            print(f"Running {func.__str__().split(' ')[1]} with arguments {args}, keyword arguments {kwargs}")
        return func(*args, **{a:kwargs[a] for a in kwargs})
    return wrapper

@logFirstLevel
def f1(*args, **kwargs):
    print("Testfunction:")
    print(args)
    print(kwargs)
    f2()

@logFirstLevel
def f2(*args, **kwargs):
    print("reached f2!")

f1(3, 4, baseCase=3, logDepth=-1)
