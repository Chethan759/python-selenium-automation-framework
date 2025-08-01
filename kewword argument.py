"""def wish(name,message):  #keyword argument
    print("hello",name,message)
wish("chethan","Goodmorning")
wish(name="chethan",message="goodmorning")
wish("chethan",message="goodmorning")
wish(message="goodmorning",name="chethan")"""

"""def wish(name="guest"): # Default Argument
    print("hello",name)
wish()"""


"""def sum(*n):
    total=0
    for x in n:
        total=total+x
    print("The sum is",total)
sum(100,200,300) """

"""def sample(n): #passing list inside the function
    for x in n:
        print(x)
reffer=["chethan","raj",20]
sample(reffer)"""

"""def guest(d,*n):  # passing both positional and variable argument
    print(d)
    for x in n:
        print(x)
guest("chthan",10,20,30)"""

"""def raj(*name):  #by using tha index value we can fetch the data
    print("hello",name[3])
raj("chethan","manu","tan","san")"""

"""def kwpair(**name): # we can pass dictiory key value pair as a argument 
    print("My name is", name)
kwpair(san="dog",gahah="rames")"""


def q1(sam="manipal"):
    print("the name of docter is",sam)
q1()



