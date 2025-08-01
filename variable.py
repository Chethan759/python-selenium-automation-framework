"""a=10
def sample():

    print("The value of b is",a)
sample()
print("The value of a is",a)"""

"""a=500     # Change the value of global variable inside the function and print it
def test():
    global a
    a=1000
    print(a)
test()
print(a)"""


"""a=700
def testpad():   # Printing both global and local variable inside the function
    a=890
    print(a)
    print(globals()['a'])
testpad()"""

"""def fact(n):
    result=n*fact(n-1)
    print(result)
fact(5)"""

"def fact(n):
    if n==1:
        return n
    else:
        return n*fact(n-1)
print(fact(5))




