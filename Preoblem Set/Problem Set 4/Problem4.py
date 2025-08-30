#Write a program to sum a list with 4 numbers.

n=int(input("Enter the number :"))

#for this que is 4
l=[]
for i in range(n):
    a=int(input())
    l.append(a)
print(sum(l))