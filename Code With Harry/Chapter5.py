#dictionary is mutable


dict1={'a':3, 'b':6, 'c':9}

print(dict1.items())
print(dict1.values())
print(dict1.keys())

dict1.update({'a':99, 'd':85})
print(dict1)

s = {1, 5, 32, 54,5, 5, 5, "Harry"}

print(s, type(s))

s.add(566)
print(s, type(s))
s.remove(1)
print(s, type(s))

s1 = {1, 45, 6, 78}  
s2 = {7, 8, 1, 78}

print(s1.union(s2))
print(s1.intersection(s2))