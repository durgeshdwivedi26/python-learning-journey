#operators 

# airthematic operators
# these operators are used between numbers
a =12
b =23
#(+,-,*,/,//,%,**)
"""
print(a+b)
print(int(30/6)) #5.0
# basic division will always give you answer in float
# % -> this operator will give you remainder 
print(26%5) #1


# ** -> this operators is used for 


# take input of 3 numbers  - principle,rate,time
# calculate there simple intreast
p = int(input("enter value of p "))
r = float(input(" enter value of r "))
t = int(input("enter value of t "))

si = (p*r*t)/100
print(f"your simple interest is {si} ")
p= int(input("enter value of p "))
r= float(input(" enter value of r "))
t = int(input("enter value of t "))

ci = (p*(1+(r/100)**t)-p)
print(f" your compund interest is {ci} ")                   


print(7/2)
print(7//2)
print(7%2)
print(2**2)
"""
#number=1025
#print(number%10)

"""
x = 10
y = 20  
z = 30
print("hello" + " durgesh")

print(x==y and y==x)
print(x>y and y>z)
print(x>=y and y>=z )
print(x<y)
print(x>=y)
print(x<=y)
"""

#changing case:

name = "Anurag"
print(name.lower())
print(name.upper())
print(name.title())
