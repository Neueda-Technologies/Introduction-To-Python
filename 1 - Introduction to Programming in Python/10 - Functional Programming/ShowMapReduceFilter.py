from functools import reduce

def add(x,y):
    return x + y
def sq(x):
    return x * x
def is_even(x):
    return (x % 2) == 0


def main():
    items = [1,2,3,4,5,6,7,8,9,10]
    
    res = list(map(sq, items))
    print(res)

    res = reduce(add, res)
    print(res)

    res= list(filter(is_even,items))
    print(res)
    
    res = list(map(lambda x: x*x, items))
    print(res)

    res = reduce(lambda x,y:x+y, res)
    print(res)

    res = list(filter(lambda x: (x%2) == 0, items))
    print(res)





    

if __name__ == "__main__":
    main()
