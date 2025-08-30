#Check that a tuple type cannot be changed in python.

a=(2,4,3,6,4)

b=list(a)

a[2]=8

print(type(a))
print(type(b))