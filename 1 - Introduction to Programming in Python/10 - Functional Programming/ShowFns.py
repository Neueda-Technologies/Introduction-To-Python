def sq(x):
    return x * x

def cube(x):
    return x * sq(x)

lam1 = lambda x: x * x * x

lam2 = lambda x: x * sq(x)

lam3 = lambda x: cube(x)


def main():
    ans = sq(7)
    print(ans)
    
    ans = cube(4)
    print(ans)
    
    ans = lam1(10)
    print(ans)
    
    ans = lam2(10)
    print(ans)
    
    ans = lam3(10)
    print(ans)
    

if __name__ == "__main__":
    main()
