#.....comments in python(using #)
# hello i am durgesh

# multiline comments ya docs string in python(using """ """)
"""hello i am durgesh
i am learning python"""

# variables in python
# example of variable

a = 10  
age = 20
name = "harsh"

#....there are 3 types of rules that are not used in python for variable names...
""" 1)you can not use number at variable start
      1sher = "harsh bhaiya"
    2)you can not use spaces in variable
    she r = "harsh bhaiya"
3)you can not use special characters in variable(@#$)
     @sher = "harsh bhaiya"""

# Naming conventions in python
#there are 3 types spaces showng variables in python
#1) pascal case(starting latter and space in between words are capital)
NumberOne = 1
#2) camel case(starting latter is small and space in between words are capital)
numberOne = 2
#3) snake case(underscore in between words)      
number_one = 1
      

#data types in python
 #....NUMBER
 #1) integer type( -1,-2,-3,0,1,2,3)
number = 5
print(type(number))

 #2) float type( -1.2,-2.01,-3.320,3.0,1.0,2.65,3.30)
 #its stored frection value(22/7) and decimal value(3.14)
a = 22/4
b= 3.14
print(type(a))
print(type(b)) 

#3) complex type( 32j)
c = 32j
print(type(c))

#.... STRING
A = "Hello MY name is DURGESH"
print(type(A))

 #....BOOLEAN 
d = True
e = False
print(type(d))
print(type(e))


# STRINGS INDEXING
"""POSITIVE INDEXING"""
A = "Hello MY name is DURGESH"
print(A[0])  # Output: H
print(A[6])  # Output: M
print(A[10]) # Output: a
"""NEGATIVE INDEXING"""
print(A[-3]) # Output: E
print(A[-9],A[9]) # Output: n

#STRING SLICING
B = "i am a coder"
print(B[0:4:2]) # Output: i am
phone = "+91-1234567890"
print(phone[:3]) # Output: +91
print(phone[4:]) # Output: -1234567890
c = "Sheryansh"
print(c[0:4:1])
#boolean
value = True
print(type(value))
