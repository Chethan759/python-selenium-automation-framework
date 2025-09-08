new=[1,2,3,4,5,6,7,8,9]
x=filter(lambda x:x%2==0,new)
y=list(x)
print(y)

x=map(lambda x:x**2,new)
y=list(x)
print(y)

