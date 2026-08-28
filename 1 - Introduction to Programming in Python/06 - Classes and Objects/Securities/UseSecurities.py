from Security import Security

'''
sec1 = Security()
sec1.foo(200)
sec1.bar(50)
'''

'''
aaa = Security("ABCD123456", "AAA")
fb = Security("87362534", "FB")
'''

'''
fb = Security("87362534", "FB")
print("fb id is %s" % fb.id)
'''

'''
fb = Security("87362534", "FB")
print("fb ==> %s" % fb.toString())
'''

'''
aaa = Security("AAA")
print("aaa ==> %s" % aaa.toString())
fb = Security("FB")
print("fb ==> %s" % fb.toString())
'''


'''
print("Next Id for security  %d" % Security.getNextID())
'''


print(Security.getNextID())
print(Security.getLogo())

fb = Security("FB")
print(fb.getNextID())
print(fb.getLogo())