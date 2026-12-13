# doel van het bestand: functies om te checken of een input geldig is

def isNumeric(x)->bool: return isinstance(x, int) or isinstance(x, float)
def isBetween(x, lower, upper)->bool: return isNumeric(x) and isNumeric(lower) and isNumeric(upper) and lower <= x and x <= upper 


def main():
    print(isBetween(5, 'a', 10))
    print(isBetween(5, 4, 10))
    print(isBetween(5, 8, 10))

if __name__=="__main__": main()