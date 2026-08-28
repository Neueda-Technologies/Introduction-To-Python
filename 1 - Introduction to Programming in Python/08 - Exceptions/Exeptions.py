
# Keep repeating until user enters a valid number
while True:
    try:
            inp = input("Enter a number? ")
            n = int(inp)
            print("NUmber is %d" % n)
            break
    except ValueError:
            print("Error - non numeric input")    
            
while True:
    try:
            inp = input("Enter a number? ")
            n = int(inp)
            print("NUmber is %d" % n)
            break
    except ValueError as err:
            print("Exception is: %s" % err)


import sys
try:
    fh = open('favNum.txt')
    str = fh.readline()
    num = int(str.strip())
    print("The number in the file is %d" % num)
except OSError as err:
    print("OSError occurred: %s" % err)
except ValueError as err:
    print("ValueError occurred: %s" % err)
except:
    print("Some other error occurred")

def print_value(i, list):
    print(list[i])
    

l = [1, 2, 3, 4]
print_value(2, l)
#print_value(5, l)

try:
    print_value(2, l)
    print_value(3, l)
    print_value(5, l)
except IndexError as e:
    print('Exception: ', e)
else:
    print('All OK')


try:
    print_value(2, l)
    print_value(3, l)
except IndexError as e:
    print('Exception: ', e)
else:
    print('All OK')
finally:
    print('Always runs')
    
    
def print_alt_value(i, list):
    if i > len(list):
        raise ValueError('Invalid length ' + str(i))
    print(list[i])

try:
    print_alt_value(7, l)
except ValueError as e:
    print(e)

from UDFError import UserError
try:
    raise UserError("Operator Error")
except UserError as err:
    print("User error detected. Value is %s" % err.value)



