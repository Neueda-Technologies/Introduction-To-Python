from Security.Security import Security

print(Security.getNextID())
print(Security.getLogo())

fb = Security("FB")
print(fb.getNextID())
print(fb.getLogo())

print(Security.__doc__)

print(fb)

nflx = Security("NFLX")
googl = Security("GOOGL")
del nflx, googl


print(str(fb))
print(repr(fb))