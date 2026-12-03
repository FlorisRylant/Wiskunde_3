def getTrackedFiles():
    with open("tracked_files.txt", "r") as src:
        data = src.readlines()
        src.close()
    data = [i.replace("\n", "") for i in data]
    return data

def getStats(filePath):
    out = {}
    with open(filePath, "r") as src:
        data = [i.replace("\n", "") for i in src.read().split("\n")]
        src.close()
    out["lineCount"] = len(data)
    out["emptyLines"] = sum([1 if (i=="" or i[0]=="#") else 0 for i in data])
    blockText = "".join(data)
    out["characters"] = len(blockText)
    out["spaces"] = blockText.count(" ")
    out["fullLines"] = out["lineCount"] - out["emptyLines"]
    out["nonSpaceCharacters"] = out["characters"] - out["spaces"]
    return out

def testing():
    print(f"Running tracker.py at {__file__}")
    
    print(getTrackedFiles())
    print(getStats("Readme.MD"))

if __name__=="__main__": testing()