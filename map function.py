"""l=[1,2,3,4,5]  # map function
def square(n):
    return(n*n)
l1=list(map(square,l))
print(l1) """

"""l=[5,10,15,20,25,30]
a=0
for x in l:
    a=a+x
print(a)"""

from functools import *
l=[5,10,15,20]
result=reduce(lambda a,b:a+b,l)
print(result)


