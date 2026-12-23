#assignment operstors
#short hand operators
#(+=,-=,*=,/=,//=,%=,**=)



#.....comparison operators.......
# comparision operator reult will always be in boolean
#(==,!=,<,>,<=,>=)
print(12==12.01) #false
print(45!=34) #true
print(5<=6)   #true

a =10
b = 20
c =30
d =5

#....logical operator....
#(and,or,not)
#and operator
# -> all the comparisions must be true, then only the reults
# will be true
# if even a single comparisions is false whole results will be
#false
print(c>b and c>a and c>d)


# or operator
# out of all the comparisions if even a single comparisions is
 # true then the whole reults will be true
print(12 != 12 or 34 > 56 or 78 != 78 or 34 > 78)


#...not operator
 # this operator converts true to false and false to true

print(not 12==12)
print((not 12 !=45 or 12 ==34 or not bool(0)) or (23 == 23 and 45 != 34 and 34 > 89))

