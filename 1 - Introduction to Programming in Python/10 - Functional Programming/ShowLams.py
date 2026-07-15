msgLam = lambda x, y, z: print("lambda arguments are %d, %d and %d " % (x,y,z))

hwLam = lambda: (print("Hello World"))



def main():
    msgLam(3,4,5)
    
    hwLam ()


    

if __name__ == "__main__":
    main()