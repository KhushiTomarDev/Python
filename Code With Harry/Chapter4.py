#unlike strings, lists are mutable

s='Khushi'
print(s[1])

#s[1]='k'
#print(s[1]) string is not mutable

k=list(s)
print(k)
print(k[1])

k[1]='k'
print(k)
print(k[1])

k.append('r')
print(k)

z=[11,1,65,34,76,54]
z.sort()
print(z)
z.sort(reverse=True)
print(z)
z.reverse()
print(z)
z.insert(0,2)
print(z)
z.pop(2)
print(z)
print(z.pop(2))
print(z)
z.remove(2)
print(z)

#tuple is immutable

a=(45,3,45,7,2,45)
x=a.count(45)
z=a.index(45)
print(x)
print(z)

myTuple=(1,2,3,4)
a,b,c,d=myTuple
print(a,b,c,d)

