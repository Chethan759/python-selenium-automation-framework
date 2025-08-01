"""def even(x):
    if x%2==0:
        return True
    else:
        return False
l=[2,4,6,8,10,12,14,15,17,20]  #use filter method to find even number
l1=list(filter(even,l))
print(l1)"""
"""sum=lambda a,b:a+b
print(sum(9,10))"""

"""sum=lambda a,b:a+b
a=int(input("Enter the value"))
b=int(input("Enter the value"))
print("The value of a and b is",sum(a,b))"""

"""l=[2,4,6,8,10,12,14,15,17,20]
l1=list(filter(lambda x:x%2==0,l))
print(l1) """

"""a=10
area=((22/7)*(a*a))
print(area)"""

"""def area(a):  # calulating area of circle by using list as a input
     for x in a:
        b=3.142*(x*x)
        print("The area of circle is",b)
values=[10,20,30,40]
area(values) """

ages = [5, 12, 17, 18, 24, 32]
def vote(values):
    if values>=18:
        return True
    else:
        return False
majer=list(filter(vote,ages))
print(majer)




