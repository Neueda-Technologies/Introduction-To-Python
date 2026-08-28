def message(start, end):
    return lambda msg: print("%s %s %s" % (start, msg, end))

def fib() :
    tup = (1, -1)
    
    def retFunc():
        nonlocal tup
        tup = (tup[0] + tup[1],  tup[0])
        return tup[0]
        
    return retFunc



def main():
    dispMessge = message("[---", "---]")

    dispMessge("Hello")
    dispMessge("World")
    
    f = fib()
    print(f())
    print(f())
    print(f())
    print(f())
    print(f())
    print(f())





    

if __name__ == "__main__":
    main()