#Type conversion
a = 5
a = float(a)
print(type(a))

b =  "3.14"
b = int(b)
print(type(b))

#b = float(b) #this will give error because string cannot be converted to integer


boolean_value = True
boolean_value = int(boolean_value)

a =12.45
b = 0
c = 0.0
d = ""
e = "hello"
f = None

print(bool(a))
print(bool(b))
print(bool(c))
print(bool(d))
print(bool(e))
print(bool(f))


#there are falsy values at false in python
#1) False 
#2) 0
#3) 0.0
#4) ""   
#5) []    
#6) ()
#7) {}
#8) none