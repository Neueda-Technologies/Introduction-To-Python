def apply(x,y, fn):
    return fn(x,y)

def concat(str1, str2):
    return str1 + str2

def flip(fn):
    return lambda x, y : fn(y, x)



def main():
    res1 = apply(10,20, lambda x,y: x + y)
    print(res1)

    res2 = apply(10,20, lambda x,y: x * y)
    print(res2) 
    
    res1 = print(concat(" Hello ", " World" ))

    flipConcat = flip(concat)

    res1 = print(flipConcat(" Hello ", " World" ))



    
if __name__ == "__main__":
    main()
